// Standalone prefilter for the spectral triple with an exceptional column.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cassert>
#include <cstdint>
#include <ctime>
using namespace std;
using U=uint64_t;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
int y[212],pv[212],countC[53],C[53][4],s[53],lo,hi,bound,lim;
struct Entry{int n,t,e;};struct Block{Entry a[24];int k;};Block block[27];
constexpr U ALL=(U(1)<<53)-1;
inline U rot(U x,int k){return ((x>>k)|(x<<(53-k)))&ALL;}
long long nodes[28],passes[28],trials;
clock_t start;
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(const char* str){
 printf("%s y3=%d t=%.2f trials=%lld ",str,y[3],elapsed(),trials);
 for(int j=0;j<=bound;j++){if(!nodes[j])break;printf("%d:%lld/%lld ",j?P[j-1]:1,nodes[j],passes[j]);}
 puts("");fflush(stdout);
}
bool parcheck(int i,U f,U triple){
 int r=0,b[27]{};
 if(__builtin_popcountll(f)<i-1)return true;
 for(U a=f;a;a&=a-1){
    int w=s[__builtin_ctzll(a)];
    while(w){
       int j=__builtin_ctz(w);if(!b[j]){b[j]=w;r++;break;}w^=b[j];
    }
    if(r==i)return false;
 }
 if(r<i-1)return true;
 int h=0;
 for(int j=i-1;j>=0;j--)if(!b[j]||__builtin_parity(b[j]&h))h|=1<<j;
 auto same=[&](int c){
   int* a=C[c];int t=__builtin_parity(h&a[0]);
   return t==__builtin_parity(h&a[1])&&t==__builtin_parity(h&a[2]);
 };
 bool all=false,diff=false;
 for(U a=f;a;a&=a-1){
    if(same(__builtin_ctzll(a)))all=true;else diff=true;
    if(all&&diff)return false;
 }
 if(!diff)return true;
 bool ex=false;
 for(U a=triple;a;a&=a-1)if(same(__builtin_ctzll(a))){if(ex)return false;ex=true;}
 return true;
}
void dfs(int i,U f,U t){
  nodes[i]++;
  if(i>=4&&!parcheck(i,f,t))return;
  passes[i]++;
  if(i==bound)return;
  auto &B=block[i];U choices=!i?2:i==1?((U(1)<<hi)-(U(1)<<lo)):ALL;
  if(i>=7&&211/P[i]==211/P[i-1])choices&=ALL<<y[P[i-1]];
  for(int k=0;k<B.k&&choices;k++)if(B.a[k].e==1)choices&=~rot(f,y[B.a[k].t]);
  while(choices){
    if((++trials&1048575)==0&&elapsed()>lim){report("LIMIT");exit(2);}
    int v=__builtin_ctzll(choices);choices&=choices-1;U nf=f,nt=t;int j=0;
    for(;j<B.k;j++){
       auto [n,q,e]=B.a[j];int c=y[n]=(y[q]+e*v)%53;
       if(countC[c]>=4)break;
       s[c]^=pv[n];C[c][countC[c]++]=pv[n];
       if(countC[c]==3)nt|=U(1)<<c;
       if(countC[c]==4){nt&=~(U(1)<<c);nf|=U(1)<<c;}
    }
    if(j==B.k)dfs(i+1,nf,nt);
    while(j){int n=B.a[--j].n;--countC[y[n]];s[y[n]]^=pv[n];}
    if(i==1)report("DONE_PREFIX");
  }
}
int main(int argc,char**argv){
 if(argc!=5)return 1;
 lo=atoi(argv[1]);hi=atoi(argv[2]);bound=atoi(argv[3]);lim=atoi(argv[4]);
 assert(lo>=0&&hi<=53&&lo<hi&&bound<=27);
 for(int n=2;n<=211;n++){
   int i=26;while(i>=0&&n%P[i])i--;if(i<0)continue;
   int t=n,e=0;while(t%P[i]==0){t/=P[i];e++;}
   auto &b=block[i];assert(b.k<24);b.a[b.k++]={n,t,e};
   pv[n]=pv[t]^((e&1)<<i);
 }
 start=clock();countC[0]=1;dfs(0,0,0);report("DONE");
}
