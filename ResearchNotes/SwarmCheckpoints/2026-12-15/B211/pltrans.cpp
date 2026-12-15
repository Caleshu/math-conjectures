// Exploratory search for p-1 independent translates of a p-graph in the affine plane.
#include <algorithm>
#include <cstdio>
#include <ctime>
#include <cstring>
#include <cstdlib>
#include <cassert>
using namespace std;
using U=__uint128_t;
int p,lim,f[13],z[13];long long cases,nodes;
U adj[125];clock_t start;
inline int cnt(U x){return __builtin_popcountll(x)+__builtin_popcountll(x>>64);}
inline int first(U x){return (uint64_t)x?__builtin_ctzll(x):64+__builtin_ctzll(x>>64);}
int mod(int x){return (x+p*20)%p;}
void search(int i,U m,bool line){
  if((++nodes&1048575)==0&&(clock()-start)/CLOCKS_PER_SEC>=lim){printf("LIMIT graphs=%lld nodes=%lld\n",cases,nodes);exit(2);}
  if(i==p-1){
    if(!line){
    for(int t=0;t<p;t++){
     int a=0,b=0;
     for(int j=0;j<p;j++)a|=1<<mod(f[j]-t*j);
     if(__builtin_popcount(a)==p)continue;
     for(int j=0;j<p-1;j++)b|=1<<mod(z[j]%p-t*(z[j]/p));
     if(__builtin_popcount(b)==p-1)return;
    }
    printf("FOUND p=%d f",p);for(int j=0;j<p;j++)printf(" %d",f[j]);printf(" S");
    for(int j=0;j<i;j++)printf(" %d,%d",z[j]/p,z[j]%p);puts("");exit(0);}
    return;
  }
  while(m&&cnt(m)>=p-1-i){
    int j=first(m);m&=m-1;z[i]=j;
    bool nl=line&&(i<2||mod((z[1]/p)*(j%p)-(j/p)*(z[1]%p))==0);
    search(i+1,m&adj[j],nl);
  }
}
void go(int i){
 if(i<p){
   for(f[i]=0;f[i]<p;f[i]++)go(i+1);
   return;
 }
 cases++;
 U no=0;
 for(int i=0;i<p;i++)for(int j=0;j<p;j++)no|=U(1)<<(mod(i-j)*p+mod(f[i]-f[j]));
 for(int i=0;i<p*p;i++){
   adj[i]=0;
   for(int j=i+1;j<p*p;j++)if(!(no>>(mod(j/p-i/p)*p+mod(j%p-i%p))&1))adj[i]|=U(1)<<j;
 }
 search(1,adj[0],true);
}
int main(int argc,char**argv){
 if(argc!=3)return 1;p=atoi(argv[1]);lim=atoi(argv[2]);assert(p==5||p==7||p==11);
 start=clock();f[2]=1;go(3);
 printf("DONE p=%d graphs=%lld nodes=%lld\n",p,cases,nodes);
}
