// Necessary arithmetic test for central symmetry after projection.
#include <algorithm>
#include <array>
#include <vector>
#include <cstdio>
#include <ctime>
#include <cstdlib>
#include <numeric>
#include <cassert>
#include <cstdint>
using namespace std;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
using U=uint64_t;
using V=array<int,28>;
struct Set{
 U a[4];
 inline void insert(int i){a[i/64]|=U(1)<<(i%64);}
 inline Set rotated(int d)const{
     // Positions u such that u + d mod 210 is in this.
     U t[8]={a[0],a[1],a[2],a[3]|(a[0]<<18),(a[0]>>46)|(a[1]<<18),(a[1]>>46)|(a[2]<<18),(a[2]>>46)|(a[3]<<18),0};
     int k=d/64,h=d%64;Set b;
     for(int i=0;i<4;i++)b.a[i]=h?(t[k+i]>>h)|(t[k+i+1]<<(64-h)):t[k+i];
     b.a[3]&=(1<<18)-1;return b;
 }
};
int weights[212],point[210],sum[210][210],inv[53];V v[212];int cnt[27],block[27][64],small[27],lrg[27],co[27][50];
long long nodes[28],rank0[28],full,seen; int bound,stop,level,lo,hi,w2;
clock_t start;
void describe(const char*c){
 printf("%s %d T=%.3f full=%lld\n",c,w2,(clock()-start)/double(CLOCKS_PER_SEC),full);
 for(int j=0;j<=stop;j++)if(nodes[j])printf(" %d:%lld/%lld",j,nodes[j],rank0[j]);puts("");fflush(stdout);
}
inline void timeout(){if((++seen&1048575)==0&&clock()-start>bound*CLOCKS_PER_SEC){describe("LIMIT");exit(2);}}
bool allowed(int i,int d){
  V mat[28]{};
  for(int z=1;z<=105;z++){
    int x=point[sum[d][z]],y=point[sum[d][210-z]];
    if(!x||!y)continue;
    V r;for(int k=0;k<i;k++)r[k]=v[x][k]+v[y][k];r[i]=51;
    for(int k=i;k>=0;k--)if(r[k]){
       if(!k)return false;
       if(!mat[k][k]){
          int s=inv[r[k]];
          for(int j=0;j<=k;j++)mat[k][j]=r[j]*s%53;
          break;
       }
       int s=r[k];
       for(int j=0;j<k;j++)r[j]=(r[j]+2809-s*mat[k][j])%53;
    }
  }
  // Reduce the projected labels modulo the relations, with multiplicity.
  int counts[256]{};V keys[256];
  for(int a=0;a<210;a++)if(point[a]){
      V r=v[point[a]];
      for(int k=i-1;k>0;k--)if(mat[k][k]&&r[k]){
          int s=r[k];r[k]=0;
          for(int j=0;j<k;j++)r[j]=(r[j]+2809-s*mat[k][j])%53;
      }
      unsigned h=0;for(int k=0;k<i;k++)h=h*59+r[k];
      h=(h^(h>>8)^(h>>16))&255;
      while(counts[h]&&keys[h]!=r)h=(h+1)&255;
      if(!counts[h])keys[h]=r;
      if(++counts[h]>4)return false;
  }
  return true;
}
bool rankcheck(int i,int d){
 if(d!=-1)return allowed(i,d);
 for(int x=0;x<210;x++)if(allowed(i,x))return true;
 return false;
}
int norm3[210];
void dfs(int i,Set present,Set low,int dup){
 timeout();++nodes[i];
 if(i>=level&&(i==level||i==stop||i%3==1)){
   if(!rankcheck(i,dup))return;
   ++rank0[i];
 }
 if(i==stop){
   if(++full<5){
      printf("CASE d %d ",dup);for(int k=0;k<i;k++)printf(" %d",weights[P[k]]);puts("");fflush(stdout);
   }
   return;
 }
 int p=P[i];Set fix{},hit{};
 int n=lrg[i];
 if(i>=3){
    for(int k=0;k<n;k++){
       int r=weights[co[i][k]];
       auto x=present.rotated(r);
       if(dup!=-1){for(int t=0;t<4;t++)fix.a[t]|=x.a[t];}
       else{
          Set y{};if(k<small[i])y=low.rotated(r);
          for(int t=0;t<4;t++)fix.a[t]|=(x.a[t]&hit.a[t])|y.a[t],hit.a[t]|=x.a[t];
       }
       if(fix.a[0]==~U(0)&&fix.a[1]==~U(0)&&fix.a[2]==~U(0)&&fix.a[3]==((1<<18)-1))return;
    }
 }
 int bottom=i&&p>=17&&211/p==211/P[i-1]?weights[P[i-1]]:0;
 for(int t=0;t<4;t++){
   U x=~fix.a[t];if(t==3)x&=(1<<18)-1;
   for(;x;x&=x-1){
      int a=t*64+__builtin_ctzll(x);
      if(a<bottom||(!i&&a!=w2)||(i==1&&a!=norm3[a]))continue;
      int dd=dup,k=0;Set A=present,B=low;
      for(;k<cnt[i];k++){
         int m=block[i][k],r=weights[m]=sum[a][weights[m/p]];
         if(point[r]){
             if(dd!=-1||(m<=105&&point[r]<=105))break;
             dd=r;
         }else point[r]=m;
         A.insert(r);if(m<=105)B.insert(r);
      }
      if(k==cnt[i])dfs(i+1,A,B,dd);
      for(int j=0;j<k;j++){
          int m=block[i][j],r=weights[m];if(point[r]==m)point[r]=0;
      }
   }
 }
}
int main(int argc,char**argv){
 if(argc!=6)return 1;lo=atoi(argv[1]);hi=atoi(argv[2]);level=atoi(argv[3]);stop=atoi(argv[4]);bound=atoi(argv[5]);
 assert(level>3&&level<=stop&&stop<=27);start=clock();
 for(int i=0;i<210;i++)for(int j=0;j<210;j++)sum[i][j]=(i+j)%210;
 for(int i=0;i<53;i++)for(int j=1;j<53;j++)if(i*j%53==1)inv[i]=j;
 for(int m=2;m<=211;m++){
    int a=m,k=-1;
    for(int i=0;i<27;i++)while(a%P[i]==0){a/=P[i];v[m][i]++;k=i;}
    if(a!=1)continue;
    assert(cnt[k]<64);block[k][cnt[k]++]=m;
    if(m%(P[k]*P[k])!=0){
       if(m<=105)small[k]++;
       assert(lrg[k]<50);co[k][lrg[k]++]=m/P[k];
    }
 }
 point[0]=1;Set a{};a.insert(0);
 for(w2=lo;w2<=hi;w2++)if(210%w2==0&&210/w2>=7){
   for(int x=0;x<210;x++){
      norm3[x]=x;
      for(int u=1;u<210;u++)if(gcd(u,210)==1&&u*w2%210==w2)norm3[x]=min(norm3[x],x*u%210);
   }
   dfs(0,a,a,-1);describe("END");
 }
 printf("DONE %lld\n",full);
}
