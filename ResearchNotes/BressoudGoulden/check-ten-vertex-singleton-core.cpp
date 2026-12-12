// GNU C++17. Input: McKay tourn8.txt, one 28-bit upper triangle per line.
// Replay order 8 cores: compile with -DR=7 and use McKay tourn7.txt.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>
#ifndef R
#define R 8
#endif
static_assert(R==7 || R==8 || R==9, "Use an ordinary catalogue of order 7 or 8");
constexpr int r=R,U=1<<r,F=U-1,D=2*r*r,E=r*(r-1)/2;
constexpr int pow3(int n){return n?3*pow3(n-1):1;}
constexpr int T=pow3(r);
using Z=int64_t;
using namespace std;
struct State {int a,i,j,o;};
array<State,T> st;
array<int,U> od,pc;
array<int,r> wins;
vector<Z> O,K;
vector<int> full;
int closure(int a,bool reversed){
 int was;
 do{was=a;for(int s=a;s;s&=s-1){int v=__builtin_ctz(s);a|=reversed?(F^(wins[v]|(1<<v))):wins[v];}}while(a!=was);
 return a;
}
void init(){
 int n=0;
 for(int s=0;s<U;s++){pc[s]=__builtin_popcount(s);od[s]=n;int j=pc[s];n+=2*j*(j-1)+2;}
 O.resize(n);
 n=0;
 for(int z=0;z<T;z++){auto &v=st[z];v.o=n;for(int h=z,j=0;h;h/=3,++j)if(h%3){v.a|=1<<j;if(h%3==1)v.i|=1<<j;}v.j=pc[v.a];n+=2*v.j*v.j+2;if(v.a==F)full.push_back(z);}
 K.resize(n);
}
// Preconditions: f[0..D] is a nonzero, nonnegative, unimodal coefficient sequence.
// Calculate exact extremal comparison sums, separately by parity, including zero padding.
struct ComparisonExtrema { int minNeg[2], maxPos[2]; };
ComparisonExtrema comparison_extrema(const int64_t *f, int D){
  auto get=[&](int i)->int64_t{return i<0||i>D?0:f[i];};
  const int m=std::max_element(f,f+D+1)-f;
  int q=m+1;while(q<=D&&get(q)==get(m))++q;
  ComparisonExtrema e;
  for(int p=0;p<2;++p){
    e.maxPos[p]=(2*m-1)-(((2*m-1)-p)&1);
    e.minNeg[p]=(m+q)+((p-(m+q))&1);
  }
  int lastGreater=D, firstSmaller=D+1;
  for(int u=-2;u<m;++u){
    const auto a=get(u);
    while(lastGreater>=m&&get(lastGreater)<=a)--lastGreater;
    if(a>0)while(firstSmaller>m&&get(firstSmaller-1)<a)--firstSmaller;
    for(int p=0;p<2;++p){
      int v=lastGreater-((lastGreater-(p-u))&1);
      if(v>=m)e.maxPos[p]=std::max(e.maxPos[p],u+v);
      if(a>0){
        int w=firstSmaller+(((p-u)-firstSmaller)&1);
        e.minNeg[p]=std::min(e.minNeg[p],u+w);
      }
    }
  }
  return e;
}

long long cores=0,oddFails=0,evenFails=0,nonuni=0;
void examine(const string &line){
 fill(wins.begin(),wins.end(),0);
 for(int a=0,b=0;a<r;a++)for(int v=a+1;v<r;v++,b++)if(line[b]=='1')wins[a]|=1<<v;else wins[v]|=1<<a;
 fill(O.begin(),O.end(),0);O[0]=1;
 for(int s=1;s<U;s++){
  const int j=pc[s], w=2*j-1, len=2*(j-1)*(j-2)+1;
  Z *c=&O[od[s]];
  for(int b=s;b;b&=b-1){
   int v=__builtin_ctz(b),p=s^(1<<v),k=2*pc[p&wins[v]];
   const Z *a=&O[od[p]];
   for(int i=0;i<len;++i)c[k+i]+=a[i];
   for(int i=0;i<len;++i)c[k+w+i]-=a[i];
  }
  for(int i=1,e=2*j*(j-1);i<=e;i++)c[i]+=c[i-1];
 }
 fill(K.begin(),K.end(),0);K[0]=1;
 for(int z=1;z<T;z++){
  const auto [s,g,j,o]=st[z];
  const int w=2*j, len=2*(j-1)*(j-1)+1;
  Z *c=&K[o];
  for(int b=s;b;b&=b-1){
   int v=__builtin_ctz(b),bit=1<<v,p=s^bit,sgn=!!(g&bit);
   int k=2*pc[p&wins[v]]+1-sgn;
   const Z *a=&K[st[z-pow3(v)*(2-sgn)].o];
   for(int i=0;i<len;i++)c[k+i]+=a[i];
   for(int i=0;i<len;i++)c[k+w+i]-=a[i];
  }
  for(int i=1,e=2*j*j;i<=e;i++)c[i]+=c[i-1];
  const Z *a=&O[od[s]];
  for(int i=0,e=2*j*(j-1),k=2*pc[g];i<=e;i++)c[k+i]+=a[i];
 }
 for(int z:full){
  const auto [s,g,j,o]=st[z];
  if(closure(g,false)!=F||closure(F^g,true)!=F)continue;
  ++cores;
  const Z *f=&K[o];
  Z mass=0;
  bool down=false,bad=false;
  for(int i=0;i<=D;++i){mass+=f[i];if(i&&f[i]<f[i-1])down=true;if(down&&i&&f[i]>f[i-1])bad=true;}
  Z want=1;for(int i=1;i<=2*r+1;++i)want*=i;want/=U;assert(mass==want);
  if(bad){++nonuni;if(nonuni==1)cerr<<"Nonunimodal "<<line<<" root wins "<<g<<"\n";}
  if(bad)continue;
  const auto e=comparison_extrema(f,D);
  const auto *minNeg=e.minNeg,*maxPos=e.maxPos;
#ifdef CHECK_QUADRATIC
  int bruteNeg[2]={10000,10000},brutePos[2]={-10000,-10000};
  // For a full finite test it suffices to use u=-2,-1 as leading zeros and v=D+1,D+2 as trailing zeros.
  // For each parity all further padded comparisons are weaker: greater sums for negatives, smaller sums for positives.
  for(int u=-2;u<=D;u++)for(int v=u+1;v<=D+2;v++){
   const Z a=u<0?0:f[u],b=(v<0||v>D)?0:f[v];
   const int s=u+v,p=s&1;
   if(b<a)bruteNeg[p]=min(bruteNeg[p],s);
   if(b>a)brutePos[p]=max(brutePos[p],s);
  }
  for(int p=0;p<2;++p){assert(minNeg[p]==bruteNeg[p]);assert(maxPos[p]==brutePos[p]);}
#endif
  if(minNeg[1]<maxPos[1]){if(!oddFails++)cerr<<"Odd compatibility failure "<<line<<" root wins "<<g<<" minNeg "<<minNeg[1]<<" maxPos "<<maxPos[1]<<"\n";}
  if(minNeg[0]<maxPos[0]){if(!evenFails++)cerr<<"Even compatibility failure "<<line<<" root wins "<<g<<" minNeg "<<minNeg[0]<<" maxPos "<<maxPos[0]<<"\n";}
 }
}
int main(int argc,char **argv){
 int skip=argc>1?stoi(argv[1]):0, take=argc>2?stoi(argv[2]):1000000;
 init();
 int lines=0,done=0;string s;
 while(getline(cin,s)){
  if(!s.empty()&&s.back()=='\r')s.pop_back();
  if(s.empty())continue;
  if(s.size()!=E||s.find_first_not_of("01")!=string::npos){cerr<<"bad input\n";return 2;}
  if(lines++<skip)continue;
  if(done==take)break;
  examine(s);++done;
 }
 cout<<"r "<<r<<" start "<<skip<<" ordinary "<<done<<" rooted-strong "<<cores<<" nonunimodal "<<nonuni<<" odd-fails "<<oddFails<<" even-fails "<<evenFails<<"\n";
 if(skip==0&&take>=6880&&done!=(r==9?191536:r==8?6880:456)){cerr<<"unexpected coverage for full run\n";return 2;}
 return nonuni||oddFails||evenFails?1:0;
}
