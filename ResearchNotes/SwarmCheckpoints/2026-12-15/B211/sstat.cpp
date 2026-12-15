// Projected admissible mod-53 normals for a four-row coloring.
#include <algorithm>
#include <vector>
#include <array>
#include <map>
#include <set>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <ctime>
using namespace std;
constexpr int p=53,pr[]={2,3,5,7,11,13};
using V=array<int,4>;using H=array<int,3>;using U=uint64_t;
constexpr U all=(U(1)<<53)-1;
int klein,coeff,exc;
int add(int a,int b){return klein?(a^b):((a+b)&3);}
int smooth[212],cnt,ar[212];V v[212];
int inv[p];
int mod(int z){int w=z%p;return w<0?w+p:w;}
int group(int a){int m=1;for(int j=0;j<4;j++)for(int t=0;t<4;t++)for(int k=0;k<4;k++)if(m>>k&1)m|=1<<add(k,a>>(j*2)&3);return __builtin_popcount(m);}
vector<V> conds(){
 set<V> s;
 for(int i=0;i<cnt;i++)for(int j=0;j<i;j++){
   int a=smooth[i],b=smooth[j];if(ar[a]!=ar[b])continue;
   if(ar[a]==exc){
      int t=1;
      for(;a*t<=211;++t)if(ar[t]!=0)break;
      if(a*t>211)continue;
   }
   V d{};int h=0;
   for(int k=0;k<4;k++){d[k]=mod(v[a][k]-v[b][k]);if(d[k])h=inv[d[k]];}
   assert(h);for(int &k:d)k=mod(k*h);
   s.insert(d);
 }
 return {s.begin(),s.end()};
}
vector<H> proj(const vector<V>& diff){
 vector<H> a;
 for(int i=0;i<p;i++)for(int j=0;j<p;j++){
   U m=all;
   for(const V& d:diff){
      int h=(d[0]+d[1]*i+d[2]*j)%p;
      if(d[3])m&=~(U(1)<<((p-h)%p));else if(!h){m=0;break;}
   }
   for(;m;m&=m-1)a.push_back({i,j,__builtin_ctzll(m)});
 }
 return a;
}
void stat(vector<H>&a){
 int mn=53,mx=0,minx=0,hits=0;
 int seen[53],lines[53*53];
 H mnv{},mxv{};
 for(int d=0;d<=53*53+53;d++){
     H u=d<53*53?H{1,d/53,d%53}:(d<53*53+53?H{0,1,d-53*53}:H{0,0,1});
     int k=d<53*53?0:d<53*53+53?1:2;
     fill(lines,lines+53*53,0);U mask=0;
     for(auto z:a){
        mask|=U(1)<<((u[0]*z[0]+u[1]*z[1]+u[2]*z[2])%53);
        int a=(k+1)%3,b=(k+2)%3;
        int h=((z[a]+2809-z[k]*u[a])%53)*53+((z[b]+2809-z[k]*u[b])%53);
        int n=++lines[h];if(n>mx)mx=n,mxv=u;
        hits+=n==28;
     }
     int n=__builtin_popcountll(mask);if(n<mn)mn=n,mnv=u;
 }
 printf("STAT %d/%d/%d n=%zu min=%d at %d,%d,%d mx=%d at %d,%d,%d hits=%d\n",klein,coeff,exc,a.size(),mn,mnv[0],mnv[1],mnv[2],mx,mxv[0],mxv[1],mxv[2],hits);fflush(stdout);
}
clock_t start;
int main(){
 start=clock();
 for(int i=1;i<p;i++)for(int j=1;j<p;j++)if((i*j)%p==1)inv[i]=j;
 for(int n=1;n<=211;n++){
    int k=n;for(int j=0;j<4;j++)while(k%pr[j]==0){v[n][j]++;k/=pr[j];}
    if(k==1)smooth[cnt++]=n;
 }
 assert(cnt==68);int tt=0,high=0;long long tot=0;map<vector<V>,int> memo;map<int,int> hist;
 for(klein=0;klein<2;klein++)for(coeff=0;coeff<256;coeff++){
    if(group(coeff)==1)continue;
    if(coeff!=1&&coeff!=96&&coeff!=57&&coeff!=102&&coeff!=187&&coeff!=93&&coeff!=106)continue;
    int cc[4]{};
    for(int j=0;j<cnt;j++){
       int n=smooth[j],r=0;for(int k=0;k<4;k++)for(int t=0;t<v[n][k];t++)r=add(r,coeff>>(k*2)&3);
       cc[ar[n]=r]++;
    }
    if(*max_element(cc,cc+4)>53)continue;
    for(exc=0;exc<4;exc++)if(cc[exc]<=52){
       tt++;
       auto v=conds();
       if(memo.count(v))continue;
       auto a=proj(v);stat(a);
       int n=a.size();memo[v]=n;hist[n/100]++;tot+=n;
       if(n>high){high=n;printf("max %d J=%d c=%d E=%d sizes %d %d %d %d D=%zu\n",n,klein,coeff,exc,cc[0],cc[1],cc[2],cc[3],v.size());}
    }
 }
 for(auto [u,j]:hist)printf(" %d:%d",u,j);puts("");
 printf("DONE t=%.3f %d unique %zu total %lld max %d\n",double(clock()-start)/CLOCKS_PER_SEC,tt,memo.size(),tot,high);
}
