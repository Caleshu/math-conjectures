// Binary rows over a C106 quotient, with no periodicity hypothesis on the last bit.
#include <algorithm>
#include <numeric>
#include <cstdint>
#include <cstring>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cassert>
using namespace std;
using U=uint64_t;
using B=uint32_t;
using V=int32_t;
constexpr U ALL=(1ull<<53)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
int h[212],ex[212][27],pl[106][106],neg[106],lp[106][106];
struct Block{int n[24],k;};
Block block[27];
int z2,lo,hi,limit,upto;
unsigned long long cnt[28],cut[28],trials,passes;
clock_t started;
double elapsed(){return double(clock()-started)/CLOCKS_PER_SEC;}
void report(const char *kind){
 printf("%s p2=%d range=[%d,%d) h3=%d t=%.3f trials=%llu ",kind,z2,lo,hi,h[3],elapsed(),trials);
 for(int j=0;j<=upto;j++){
    if(!cnt[j])break;printf("%d:%llu/%llu ",j?P[j-1]:1,cnt[j],cut[j]);}
 puts("");fflush(stdout);
}
struct Basis{
 V a[27][27];int rhs[27];B piv=0;
 void copy(const Basis& b){
    piv=b.piv;
    for(B t=piv;t;t&=t-1){
       int j=__builtin_ctz(t);memcpy(a[j],b.a[j],(j+1)*sizeof(V));rhs[j]=b.rhs[j];
    }
 }
 inline bool insert(int n,int m,int i){
    V v[27];int z=1;for(int j=0;j<i;j++)v[j]=ex[n][j]-ex[m][j];
    for(int j=i-1;j>=0;j--){
       if(!v[j])continue;
       if(!(piv>>j&1)){
          piv|=1u<<j;memcpy(a[j],v,(j+1)*sizeof(V));rhs[j]=z;return true;
       }
       auto u=a[j];
       while(v[j]){
          int64_t q=v[j]/u[j];
          if(q&1)z^=rhs[j];
          for(int k=0;k<=j;k++){
             int64_t w=v[k]-q*u[k];
             if(w>1000000000||w< -1000000000){report("OVERFLOW");exit(4);}v[k]=w;
          }
          if(v[j]){swap(z,rhs[j]);for(int k=0;k<=j;k++)swap(v[k],u[k]);}
       }
    }
    return !z;
 }
 bool rigid()const{
    if((piv&63)!=63)return false;
    int e=0;for(int j=0;j<6;j++)e+=__builtin_ctz(unsigned(a[j][j]));
    // The six core pair relations span an index with odd part irrelevant.
    // If parity is nontrivial, one power of two is already in ker Y.
    // Otherwise the quotient size on the core is only 53.
    return e<=1;
 }
};
struct State{
 U av[2];unsigned char first[106];Basis b;
};
State layer[28];
inline U rotate53(U a,int x){return ((a>>x)|(a<<(53-x)))&ALL;}
void dfs(int i){
 cnt[i]++;
 const auto &s=layer[i];
 if(i>=6&&s.b.rigid()){cut[i]++;return;}
 if(i==upto){
     if(++passes<5){
         report("candidate");for(int j=0;j<i;j++)printf("%d ",h[P[j]]);puts("");fflush(stdout);
     }
     return;
 }
 auto &b=block[i];int p=P[i];
 for(int r=(i?0:z2);r<(i?2:z2+1);r++){
    U m=!i?2:s.av[r];
    if(i==1)m&=(1ull<<hi)-(1ull<<lo);
    if(i>=7&&211/p==211/P[i-1]){
       int t=h[P[i-1]];if(r<t/53)continue;if(r==t/53)m&=ALL<<(t%53);
    }
    if(i>=3)for(int j=1;j<b.k&&m;j++){
       int n=b.n[j]/p;if(n%p==0)continue;
       m&=rotate53(s.av[r^(h[n]/53)],h[n]%53);
    }
    while(m){
       int x=r*53+__builtin_ctzll(m);m&=m-1;
       if((++trials&524287)==0&&elapsed()>limit){report("LIMIT");exit(2);}
       State &t=layer[i+1];memcpy(t.av,s.av,sizeof(t.av));memcpy(t.first,s.first,sizeof(t.first));t.b.copy(s.b);
       bool ok=true;
       for(int j=0;j<b.k;j++){
           int n=b.n[j],a=h[n]=pl[x][h[n/p]];
           int v=a/53;U u=1ull<<(a%53);
           if(!(t.av[v]&u)){ok=false;break;}
           if(t.first[a]){
              int w=t.first[a];
              if(gcd(n,w)==1&&!t.b.insert(n,w,i+1)){ok=false;break;}
              t.av[v]^=u;
           }else t.first[a]=n;
       }
       if(ok)dfs(i+1);
    }
 }
}
int main(int argc,char**argv){
 if(argc!=6)return 1;
 z2=atoi(argv[1]);lo=atoi(argv[2]);hi=atoi(argv[3]);upto=atoi(argv[4]);limit=atoi(argv[5]);
 assert(z2>=0&&z2<=1&&lo>=0&&hi<=53&&lo<hi&&upto>0&&upto<=27);
 for(int a=0;a<106;a++)for(int b=0;b<106;b++)pl[a][b]=53*((a/53)^(b/53))+(a+b)%53;
 for(int n=2;n<=211;n++){
    int i=26;while(i>=0&&n%P[i])i--;if(i<0)continue;
    auto &b=block[i];assert(b.k<24);b.n[b.k++]=n;
    memcpy(ex[n],ex[n/P[i]],sizeof(ex[n]));ex[n][i]++;
 }
 layer[0].first[0]=1;layer[0].av[0]=layer[0].av[1]=ALL;
 started=clock();dfs(0);report("DONE");printf("passes=%llu\n",passes);
}
