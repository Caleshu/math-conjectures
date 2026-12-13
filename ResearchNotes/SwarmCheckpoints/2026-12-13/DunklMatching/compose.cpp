// Profiles from arbitrary graphs of order <=9. For larger orders use complete joins and disjoint unions.
// For n<=12, identify states only by equality of the full arrays, with
// open addressing to resolve hash collisions. Larger orders stream through
// the same construction without any identification. All arithmetic integral.
#include <array>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <chrono>
#include <cstdlib>
#include <cstring>
#include <cstdio>
#include <ctime>
#include <functional>
#include <numeric>
#include <thread>
#include <vector>
using namespace std;
using ll=long long;
using ull=unsigned long long;
static auto startTime=chrono::steady_clock::now();
static double cpu(){return clock()/double(CLOCKS_PER_SEC);}
static double wall(){return chrono::duration<double>(chrono::steady_clock::now()-startTime).count();}
static double fraction=.01;
static void pace(){
  static double previous=0,last=0;
  double now=cpu();if(now-previous<.006)return;
  double wait=(now-previous)/fraction-(wall()-last);
  if(wait>0)this_thread::sleep_for(chrono::duration<double>(wait));
  previous=cpu();last=wall();
}
constexpr int MAX=22,CUT=12;
constexpr int ix(int k,int q=0){return k*(k+1)/2+q;}
constexpr int NCELL=ix(CUT/2+1),TOTAL=ix(MAX/2+1);
struct Profile{
  char code[2*MAX+1];
  int a[TOTAL];
};
struct Packed{
  char code[2*MAX+1];
  uint16_t a[NCELL];
};
static vector<Packed> pool[CUT+1];
static int order,chooseN[MAX+1][MAX+1];
static ll generated[MAX+1],tested[MAX+1],counted[MAX+1],ops;
static int slots[1<<20];
static ll numerator[MAX+1][MAX],denominator[MAX+1][MAX];
static char witness[MAX+1][MAX][2*MAX+1];
static void save(const Profile& x,int n){
  int m=ix(n/2+1);
  ull h=1469598103934665603ULL;
  for(int j=0;j<m;j++){
    assert(x.a[j]>=0&&x.a[j]<=65535);
    h=(h^x.a[j])*1099511628211ULL;
  }
  int s=(h^(h>>24))&1048575;
  auto &p=pool[n];
  while(slots[s]){
    auto &v=p[slots[s]-1];int i=0;
    for(;i<m;i++)if(v.a[i]!=x.a[i])break;
    if(i==m)return;
    s=(s+1)&1048575;
  }
  assert(p.size()<700000);
  for(int k=0;k<=n/2;k++){
    int t=0;for(int q=0;q<=k;q++)t+=x.a[ix(k,q)];
    assert(t==chooseN[n][k]-(k?chooseN[n][k-1]:0));
  }
  Packed z{};strcpy(z.code,x.code);
  for(int j=0;j<m;j++)z.a[j]=x.a[j];
  p.push_back(z);slots[s]=(int)p.size();
}
static inline Profile unpack(const Packed& x,int n){
  Profile v{};strcpy(v.code,x.code);
  for(int j=0;j<ix(n/2+1);j++)v.a[j]=x.a[j];
  return v;
}
// Expressions in prefix order, + denotes a universal extension, * union.
// Each leaf is a graph6 record, with @ the one-vertex graph.
static inline Profile cone(const Profile& f,int m){
  int n=m+1,Q=n<=CUT?n/2:order-n;Profile g{};g.code[0]='+';strcpy(g.code+1,f.code);
  for(int k=0;k<=m/2;k++){
    if(k)g.a[ix(k)]=f.a[ix(k)]+f.a[ix(k,1)];else g.a[0]=1;
    for(int q=1;q<=min(k-1,Q);q++)g.a[ix(k,q)]=f.a[ix(k,q+1)];
  }
  for(int k=0;k<n/2;k++)for(int q=0;q<=min(k,Q);q++)
    g.a[ix(k+1,q)]+=f.a[ix(k,q)];
  return g;
}
static inline Profile unite(const Profile& x,int n,const Profile& y,int m){
  Profile z{};z.code[0]='*';strcpy(z.code+1,x.code);strcat(z.code,y.code);
  int Q=n+m<=CUT?(n+m)/2:order-n-m;
  for(int a=0;a<=n/2;a++)for(int b=0;b<=m/2;b++){
    int tmax=min(n-2*a,m-2*b);
    for(int q=0;q<=min(a,Q);q++){
      int c=x.a[ix(a,q)];if(!c)continue;
      for(int p=0;p<=min(b,Q-q);p++){
        int d=c*y.a[ix(b,p)];if(!d)continue;
        for(int t=0;t<=min(Q-p-q,tmax);t++)
          z.a[ix(a+b+t,p+q+t)]+=d;
      }
    }
  }
  return z;
}
static void vectorOut(const Profile& x,int n){
  printf(" n=%d code=%s h=",n,x.code);
  for(int i=0;i<=n/2;i++)printf("%s%d",i?",":"",x.a[ix(i)]);puts("");
}
static void verify(const Profile &x,int n){
  tested[n]++;assert(x.a[0]==1);
  if(n>=2)assert(x.a[ix(1)]==n-1);
  for(int k=1;k<n/2;k++){
    ll a=x.a[ix(k-1)],b=x.a[ix(k)],c=x.a[ix(k+1)];if(!c)break;
    ll d=1LL*k*(n-1-k)*b*b,e=1LL*(k+1)*(n-k)*a*c;counted[n]++;
    if(d<e){printf("FAIL k=%d lhs=%lld rhs=%lld",k,d,e);vectorOut(x,n);fflush(stdout);exit(11);}
    if(!denominator[n][k]||(__int128)d*denominator[n][k]<(__int128)e*numerator[n][k]){
      numerator[n][k]=d;denominator[n][k]=e;strcpy(witness[n][k],x.code);
    }
  }
}
static void visit(){
  if((++ops&255)==0)pace();
  if((ops&4194303)==0){printf("progress operations=%lld cpu=%.3f wall=%.3f\n",ops,cpu(),wall());fflush(stdout);}
}
using Emit=function<void(const Profile&)>;
static void stream(int n,const Emit& emit);
static void generate(int n,const Emit &emit){
  stream(n-1,[&](const Profile& a){visit();emit(cone(a,n-1));});
  for(int m=1;m<=n/2;m++){
    stream(n-m,[&](const Profile& b){
      for(const auto &v:pool[m]){
        if(2*m==n&&strcmp(v.code,b.code)>0)continue;
        visit();emit(unite(unpack(v,m),m,b,n-m));
      }
    });
  }
}
static void stream(int n,const Emit &emit){
  if(n<=CUT){for(auto &p:pool[n])emit(unpack(p,n));}
  else generate(n,emit);
}
static void report(int n){
  printf("PASS n=%d distinctCached=%zu inputStates=%lld connectedChecked=%lld comparisons=%lld cpu=%.3f wall=%.3f\n",
       n,n<=CUT?pool[n].size():0,generated[n],tested[n],counted[n],cpu(),wall());
  for(int k=1;k<n/2;k++)if(denominator[n][k]){
    ll g=gcd(numerator[n][k],denominator[n][k]);
    printf("  k=%d ratio=%lld/%lld expression=%s\n",k,numerator[n][k]/g,denominator[n][k]/g,witness[n][k]);
  }
  fflush(stdout);
}
int main(int argc,char**argv){
  order=argc>1?atoi(argv[1]):20;assert(order>=CUT&&order<=MAX);
  if(argc>2)fraction=max(.005,min(.23,atof(argv[2])));
  for(int n=0;n<=order;n++){
    chooseN[n][0]=1;
    for(int k=1;k<=n;k++)chooseN[n][k]=chooseN[n-1][k]+chooseN[n-1][k-1];
  }

  for(int n=1;n<=order;n++){
    if(n<=CUT){
      memset(slots,0,sizeof(slots));
      if(n==1){Profile z{};strcpy(z.code,"@");z.a[0]=1;save(z,1);generated[n]++;}
      else if(n<=9){
        char path[80];snprintf(path,sizeof(path),"profiles%d.txt",n);
        FILE *f=fopen(path,"r");assert(f);
        for(;;){
          Profile z{};if(fscanf(f,"%44s",z.code)!=1)break;
          assert(z.code[0]-63==n);
          for(int j=0;j<ix(n/2+1);j++)assert(fscanf(f,"%d",z.a+j)==1);
          generated[n]++;save(z,n);
        }
        assert(!ferror(f));fclose(f);assert(!pool[n].empty());
      }else generate(n,[&](const Profile& g){generated[n]++;save(g,n);});
      for(auto &p:pool[n]){
        Profile v=unpack(p,n);
        if(n==1||v.a[ix(1)]==n-1)verify(v,n);
      }
    }else{
      stream(n-1,[&](const Profile&a){visit();generated[n]++;verify(cone(a,n-1),n);});
    }
    report(n);
  }
  printf("FINISHED through=%d operations=%lld cpu=%.3f wall=%.3f\n",order,ops,cpu(),wall());
}
