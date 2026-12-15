// Finite-field near-completion experiment, primes up to 13, dimension two.
#include <cstdio>
#include <algorithm>
#include <array>
#include <cassert>
#include <ctime>
#include <cstdlib>
using namespace std;
int p,x[24],chosen[24],M,examples,seconds;
unsigned long long countg=0,countE=0;
int plusr(int a,int b){return ((a/p+b/p)%p)*p+(a%p+b%p)%p;}
int invr(int a){return ((p-a/p)%p)*p+(p-a%p)%p;}
bool diffv[256],edge[256][256];
int allowed[32][256];
void dfs(int k,int n,int negsum){
 if(k==p-1){
    countE++;
    bool fail=false;
    for(int j=0;j<k;j++)if(!edge[negsum][chosen[j]])fail=true;
    if(!fail)return;
    int good=0;
    for(int h=0;h<p;h++){
       int mask=0;for(int j=0;j<k;j++){int a=chosen[j];mask|=1<<((a%p+h*(a/p))%p);}
       if(__builtin_popcount(mask)==k){
          int m=0;for(int j=0;j<p;j++)m|=1<<((x[j]+h*j)%p);
          if(__builtin_popcount(m)<p)good++;
       }
    }
    if(!good){printf("NO SPECTRAL g=");for(int j=0;j<p;j++)printf("%d ",x[j]);
    printf(" E=");for(int j=0;j<k;j++)printf("(%d,%d) ",chosen[j]/p,chosen[j]%p);
    puts("");exit(1);}examples++;return;
 }
 for(int j=0;j<=n-(p-1-k)&&j<n;j++){
    int a=chosen[k]=allowed[k][j],cnt=0;
    for(int h=j+1;h<n;h++)if(edge[a][allowed[k][h]])allowed[k+1][cnt++]=allowed[k][h];
    if(cnt+k+1>=p-1)dfs(k+1,cnt,plusr(negsum,invr(a)));
 }
}
void one(){
 if((++countg&8191)==0&&double(clock())/CLOCKS_PER_SEC>seconds){printf("LIMIT %llu %llu\n",countg,countE);exit(2);}
 fill(diffv,diffv+M,false);
 for(int i=0;i<p;i++)for(int j=0;j<p;j++)diffv[plusr(i*p+x[i],invr(j*p+x[j]))]=true;
 int n=0;for(int i=0;i<M;i++)if(!diffv[i])allowed[1][n++]=i;
 for(int i=0;i<M;i++)for(int j=0;j<M;j++)edge[i][j]=!diffv[plusr(i,invr(j))];
 dfs(1,n,0);
}
void generate(int i,bool full){
 if(i==p){if(full)one();return;}
 for(x[i]=0;x[i]<(full?p:2);x[i]++)generate(i+1,full||x[i]);
}
int main(int argc,char**argv){
 p=atoi(argv[1]);seconds=atoi(argv[2]);M=p*p;assert(p<=13);generate(2,false);printf("DONE %llu %llu not completable %d\n",countg,countE,examples);
}
