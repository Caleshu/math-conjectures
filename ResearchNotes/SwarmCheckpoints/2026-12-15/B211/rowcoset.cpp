// Relations among rows for the additive C4 / V4 projection.
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cassert>
#include <ctime>
#include <cstdlib>
using namespace std;
constexpr int N=10,P[]={2,3,5,7,11,13},B[]={0,1,2,3,4,5,6,7,9,11,12};
using I=int64_t;using V=array<I,N>;
V row(int r){V v{};v[r+6]=1;return v;}
V operator+(V x,V y){for(int i=0;i<N;i++)x[i]+=y[i];return x;}
V operator-(V x,V y){for(int i=0;i<N;i++)x[i]-=y[i];return x;}
struct Lattice{
 V a[N]{};
 void reduce(V &x,int j,I q)const {
    for(int i=0;i<=j;i++){x[i]-=q*a[j][i];assert(abs(x[i])<100000000);}
 }
 void add(V x){
    for(int i=N-1;i>=0;i--){
       if(!x[i])continue;
       V &r=a[i];
       if(!r[i]){if(x[i]<0)for(auto &z:x)z=-z;r=x;return;}
       while(x[i]){
          reduce(x,i,x[i]/r[i]);if(x[i])swap(r,x);
       }
       if(r[i]<0)for(auto &z:r)z=-z;
    }
 }
 V canonical(V x)const{
    for(int i=N-1;i>=0;i--)if(a[i][i]){
       I q=x[i]/a[i][i];if(x[i]%a[i][i]<0)q--;
       if(q)reduce(x,i,q);
    }
    return x;
 }
 bool contains4(int index)const{
   for(int i=0;i<4;i++){
      I d=a[i][i];if(!d||index%d)return false;index/=d;
   }
   return index==1;
 }
 int rank()const{
   int r=0;
   for(int i=0;i<N;i++)if(a[i][i]){
      if(a[i][i]%53==0)return -1;
      r++;
   }
   return r;
 }
};
int klein,assign6,e,ord,ns[212],ct,ar[212],count6[4],mx[4];
V v[212];
inline int add(int x,int y){return klein?(x^y):((x+y)&3);}
long long cases,fall,leaves,reached,good,bad,pruned,pointnum[16];
clock_t start;
void report(const char *why){
 printf("%s t=%.2f cases=%lld fall=%lld leaves=%lld reached=%lld good=%lld bad=%lld pruned=%lld points",why,double(clock()-start)/CLOCKS_PER_SEC,cases,fall,leaves,reached,good,bad,pruned);
 for(int j=0;j<16;j++)if(pointnum[j])printf(" %d:%lld",j,pointnum[j]);puts("");fflush(stdout);
}
V ef[160];int nE;
void check(const Lattice &l){
   if((++leaves&16383)==0&&double(clock()-start)/CLOCKS_PER_SEC>100){report("LIMIT");exit(2);}
   V pt[160];int n=0;
   for(int j=0;j<nE;j++){
      V d=l.canonical(ef[j]);int k=0;while(k<n&&pt[k]!=d)k++;if(k==n)pt[n++]=d;
   }
   pointnum[min(n,15)]++;
   Lattice a=l;int r=l.rank();bool ok=r>=0;
   for(int j=1;j<n&&ok;j++){a.add(pt[j]-pt[0]);ok=a.rank()==r+j;}
   if(ok){++good;return;}
   if(++bad<=20){
      printf("unresolved %d %d E%d lengths %d %d %d %d points %d\n",klein,assign6,e,mx[0],mx[1],mx[2],mx[3],n);
      if(bad==1)for(int j=0;j<n;j++){for(I k:pt[j])printf("%lld ",(long long)k);puts("");}
   }
}
int loadcount[4];
void tail(int c,const Lattice &l,int taken){
   if(l.contains4(ord)){++reached;return;}
   if(c==4){if(taken>>12&1)check(l);return;}
   for(int b:B){
      if(c==3&&!(taken>>12&1)&&b!=12)continue;
      if(b>=6&&(taken>>b&1))continue;
      int used[4]{};for(int j=1;j<=b;j++)used[add(c,ar[j])]++;
      bool ok=true;
      for(int j=0;j<4;j++)if(count6[j]+loadcount[j]+used[j]>53-(j==e))ok=false;
      if(!ok){pruned++;continue;}
      mx[c]=b;
      int m=1;while(m<=b&&add(c,ar[m])==e)m++;
      if(m>b){tail(c+1,l,taken|(1<<b));continue;}
      Lattice a=l;int saved=nE;
      V root=row(add(c,ar[m]))-v[m];
      for(int j=1;j<=b;j++){
         int r=add(c,ar[j]);V f=root+v[j];
         if(r==e){ef[nE++]=f;assert(nE<160);}
         else a.add(f-row(r));
      }
      for(int j=0;j<4;j++)loadcount[j]+=used[j];
      tail(c+1,a,taken|(1<<b));
      for(int j=0;j<4;j++)loadcount[j]-=used[j];
      nE=saved;
   }
}
int main(){
 start=clock();
 for(int n=1;n<=211;n++){
    int k=n;for(int j=0;j<6;j++)while(k%P[j]==0){v[n][j]++;k/=P[j];}
    if(k==1)ns[ct++]=n;
 }
 assert(ct==100);
 for(klein=0;klein<2;klein++)for(assign6=0;assign6<4096;assign6++){
    fill(count6,count6+4,0);
    for(int j=0;j<ct;j++){
       int n=ns[j],r=0;
       for(int k=0;k<6;k++)for(int t=0;t<v[n][k];t++)r=add(r,assign6>>(2*k)&3);
       count6[ar[n]=r]++;
    }
    if(*max_element(count6,count6+4)>53)continue;
    int mask=1;
    for(int k=0;k<4;k++)for(int t=0;t<4;t++)for(int z=0;z<4;z++)if(mask>>z&1)
       mask|=1<<add(z,assign6>>(2*k)&3);
    ord=__builtin_popcount(mask);assert(ord>=2);
    for(e=0;e<4;e++){
      if(count6[e]>52)continue;cases++;nE=0;Lattice l;
      for(int j=0;j<ct;j++){
         int n=ns[j],r=ar[n];
         if(r==e)ef[nE++]=v[n];else l.add(v[n]-row(r));
      }
      if(!l.contains4(ord)){fall++;tail(0,l,0);}
    }
 }
 report("DONE");
}
