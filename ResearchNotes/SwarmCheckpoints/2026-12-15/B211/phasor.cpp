// Y in C53, second coordinate on the continuous circle of circumference 4.
// On full columns every pair differs by a nonzero integer modulo four.
#include <cstdio>
#include <algorithm>
#include <ctime>
#include <cstdint>
#include <cassert>
#include <cstdlib>
#include <cstring>
using namespace std;
using U=uint64_t;
using V=int32_t;
constexpr U ALL=(1ull<<53)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr int D=27;
struct Entry{int n,t,e;};struct Block{Entry a[24];int k;};Block block[D];
int Y[212],x[212][D],lo,hi,lim,upto;
long long tries,cnt[D+1],cut[D+1],keep[D+1],ins,branch,forced;
clock_t start;double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(const char* z){
 printf("%s h3=%d t=%.3f trials=%lld rows=%lld branch=%lld forced=%lld ",z,Y[3],elapsed(),tries,ins,branch,forced);
 for(int j=0;j<=upto;j++){if(!cnt[j])break;printf("%d:%lld-%lld ",j?P[j-1]:1,cnt[j],cut[j]);}puts("");fflush(stdout);
}
struct Basis{
 V a[D][D];int b[D];unsigned set=0;bool odd=false;
 int value(const V *d,int i)const{
    V v[D];memcpy(v,d,i*sizeof(V));int s=0;
    for(int j=i-1;j>=0;j--){
       if(!v[j])continue;
       if(!(set>>j&1)||v[j]%a[j][j])return -1;
       int64_t r=v[j]/a[j][j];s+=int(r&3)*b[j];
       for(int k=0;k<j;k++){
         int64_t w=v[k]-r*a[j][k];if(w>1000000000||w< -1000000000)abort();v[k]=w;
       }
    }
    return s&3;
 }
 void copy(const Basis &src){
    set=src.set;odd=src.odd;
    for(unsigned t=set;t;t&=t-1){
       int j=__builtin_ctz(t);memcpy(a[j],src.a[j],(j+1)*sizeof(V));b[j]=src.b[j];
    }
 }
 bool insert(const V *d,int z,int i){
    V v[D];memcpy(v,d,i*sizeof(V));odd|=z&1;
    for(int j=i-1;j>=0;j--){
       if(!v[j])continue;
       if(!(set>>j&1)){
           set|=1u<<j;memcpy(a[j],v,(j+1)*sizeof(V));b[j]=z;return true;
       }
       while(v[j]){
          int64_t r=v[j]/a[j][j];z=(z+12-int(r&3)*b[j])&3;
          for(int k=0;k<=j;k++){
             int64_t w=v[k]-r*a[j][k];if(w>1000000000||w< -1000000000)abort();v[k]=w;
          }
          if(v[j]){swap(z,b[j]);for(int k=0;k<=j;k++)swap(v[k],a[j][k]);}
       }
    }
    return !z;
 }
 bool rigid()const{
    if((set&15)!=15)return false;
    unsigned d=1;for(int j=0;j<4;j++){if(abs(a[j][j])>3)return false;d*=abs(a[j][j]);}
    if(d==1)return true;
    if(d>3||(set&63)!=63)return false;
    return abs(a[4][4])<=3&&abs(a[5][5])<=3&&d*abs(a[4][4])*abs(a[5][5])<=3;
 }
};
int cntY[53],first[53],occupied[53],excol=-1;
int ord[D][25],len[D];
inline U rot(U mask,int k){return ((mask>>k)|(mask<<(53-k)))&ALL;}
void dfs(int i,const Basis &a,U full);
void assignBlock(int i,int j,const Basis& a,U full){
 if(j==len[i]){dfs(i+1,a,full);return;}
 int n=ord[i][j],c=Y[n],m=first[c];
 if(c==excol){assignBlock(i,j+1,a,full);return;}
 V d[D];for(int k=0;k<=i;k++)d[k]=x[n][k]-x[m][k];
 int v=a.value(d,i+1);ins++;
 if(v>=0){
    if(occupied[c]&(1<<v))return;
    forced++;occupied[c]^=1<<v;assignBlock(i,j+1,a,full);occupied[c]^=1<<v;return;
 }
 if(excol<0&&cntY[c]<=3){
    excol=c;assignBlock(i,j+1,a,full);excol=-1;
 }
 for(int z=1;z<=(a.odd?3:2);z++){
    if(occupied[c]&(1<<z))continue;
    Basis t;t.copy(a);if(!t.insert(d,z,i+1))continue;
    if(i>=3&&t.rigid()){cut[i+1]++;continue;}
    branch++;occupied[c]^=1<<z;assignBlock(i,j+1,t,full);occupied[c]^=1<<z;
 }
}
void dfs(int i,const Basis& a,U full){
 ++cnt[i];
 if(i==upto){if(++keep[i]<=2){report("candidate");for(int j=0;j<i;j++)printf("%d ",Y[P[j]]);printf("E=%d\n",excol);}return;}
 auto &b=block[i];U choices=!i?2:i==1?((1ull<<hi)-(1ull<<lo)):ALL;
 U taken=full;if(excol>=0&&cntY[excol]>=3)taken|=1ull<<excol;
 for(int j=0;j<b.k&&choices;j++)if(b.a[j].e==1)choices&=~rot(taken,Y[b.a[j].t]);
 while(choices){
    if((++tries&524287)==0&&elapsed()>lim){report("LIMIT");exit(2);}
    int v=__builtin_ctzll(choices);choices&=choices-1;
    U nf=full;int j=0;len[i]=0;
    for(;j<b.k;j++){
       auto [n,t,e]=b.a[j];int z=Y[t]+e*v;Y[n]=z%53;x[n][0]=x[t][0]+z/53;
       int c=Y[n];if(cntY[c]==4-(c==excol))break;
       if(!cntY[c]){first[c]=n;occupied[c]=1;}
       else ord[i][len[i]++]=n;
       if(++cntY[c]==4)nf|=1ull<<c;
    }
    if(j==b.k)assignBlock(i,0,a,nf);
    while(j){int n=b.a[--j].n;--cntY[Y[n]];}
 }
}
int main(int argc,char**argv){
 if(argc!=5)return 1;
 lo=atoi(argv[1]);hi=atoi(argv[2]);upto=atoi(argv[3]);lim=atoi(argv[4]);assert(lo>=0&&hi<=53&&lo<hi&&upto<=D);
 for(int n=2;n<=211;n++){
   int i=26;while(i>=0&&n%P[i])i--;if(i<0||i>=D)continue;
   int t=n,e=0;while(t%P[i]==0){t/=P[i];e++;}
   auto &b=block[i];assert(b.k<24);b.a[b.k++]={n,t,e};
   memcpy(x[n],x[t],sizeof(x[n]));if(i)x[n][i]=e;
 }
 cntY[0]=1;first[0]=1;occupied[0]=1;Basis a{};start=clock();dfs(0,a,0);report("DONE");
}
