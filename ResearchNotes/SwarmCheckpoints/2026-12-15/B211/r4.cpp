// Check that the full rows among the smooth core generate the expected lattice.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cassert>
#include <cstdlib>
#include <numeric>
#include <cstdint>
using namespace std;
constexpr int P[]={2,3,5,7,11,13};
using V=array<int64_t,6>;
V vecs[212]{};
int a[212],ns[212],cnt,klein;
int addr(int x,int y){return klein?x^y:(x+y)%4;}
struct Lattice {
 V b[6]{};
 void add(V x){
    for(int i=5;i>=0;i--){
       if(!x[i])continue;
       auto &r=b[i];
       if(!r[i]){if(x[i]<0)for(auto &z:x)z=-z;r=x;return;}
       while(x[i]){
          int64_t q=x[i]/r[i];
          for(int j=0;j<=i;j++){x[j]-=q*r[j];assert(abs(x[j])<1000000000);}
          if(x[i])swap(r,x);
       }
       if(r[i]<0)for(auto &z:r)z=-z;
    }
 }
 int idx4(){int ans=1;for(int i=0;i<4;i++)ans*=b[i][i];return ans;}
 int index(){
   int ans=1;for(int i=0;i<6;i++){assert(b[i][i]<1000);ans*=b[i][i];}return ans;
 }
};
int main(){
 for(int n=1;n<=211;n++){
   int x=n;for(int j=0;j<6;j++)while(x%P[j]==0){x/=P[j];vecs[n][j]++;}
   if(x==1)ns[cnt++]=n;
 }
 assert(cnt==100);
 for(klein=0;klein<2;klein++){
   int valid=0,failed=0,nonfull=0,zero2=0,idxs[200]{};
   for(int z=0;z<4096;z++){
      int c[4]{};
      for(int j=0;j<cnt;j++){
         int n=ns[j],y=0;
         for(int i=0;i<6;i++)for(int e=0;e<vecs[n][i];e++)y=addr(y,(z>>(2*i))&3);
         ++c[a[n]=y];
      }
      if(*max_element(c,c+4)>53)continue;
      for(int defect=0;defect<4;defect++){
         if(c[defect]>52)continue;
         valid++;int repr[4]{};bool forces2=false;
         Lattice l;
         for(int j=0;j<cnt;j++){
            int n=ns[j],y=a[n];if(y==defect)continue;
            if(!repr[y])repr[y]=n;
            else{
               V v=vecs[n];for(int i=0;i<6;i++)v[i]-=vecs[repr[y]][i];l.add(v);
               for(int i=1;i<6;i++)if(v[i])v[0]=0;
               if(v[0])forces2=true;
            }
         }
         int id=l.index();assert(id<200);idxs[id]++;
         bool missing=*min_element(c,c+4)==0;
         if(missing)nonfull++;
         if(!forces2)zero2++;
         int ord=count_if(c,c+4,[](int i){return i;});
         int mask=0;for(int i=0;i<cnt;i++){int n=ns[i];if(n%11&&n%13)mask|=1<<a[n];}
         int id4=l.idx4();int o4=__builtin_popcount(mask);
         if(id4!=o4){
            if(failed++<1000)printf("%d %d %d %d %d %d %d %d %d %d\n",klein,z,defect,c[0],c[1],c[2],c[3],id,id4,o4);
         }
      }
   }
   printf("K=%d valid=%d failed=%d missing=%d no2=%d index",klein,valid,failed,nonfull,zero2);
   for(int i=0;i<200;i++)if(idxs[i])printf(" %d:%d",i,idxs[i]);puts("");
 }
}
