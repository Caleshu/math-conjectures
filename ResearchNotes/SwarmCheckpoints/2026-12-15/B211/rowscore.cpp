// Necessary directions on the first six primes for an additive four-way projection.
#include <vector>
#include <array>
#include <algorithm>
#include <cstdio>
#include <ctime>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <numeric>
using namespace std;
using U=uint64_t;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr U ALL=(1ull<<53)-1;
struct Slot{int n,rem,e;};
struct Row{U av[4];};
struct Block{Slot s[24];int k;};
struct Core{Row r;int v;};
Block bl[27];
int mul[4][4],h[212],a[212],pw[8][4],order,A2,defect,klein;
vector<Core> states[4096];
clock_t start;int seconds;
long long counts[8],work=0;
double elapsed(){return (clock()-start)/double(CLOCKS_PER_SEC);}
inline U roll(U z,int b){return ((z>>b)|(z<<(53-b)))&ALL;}
inline void report(){
 int keep=0,gt=0,largest=0,hist[32]{};
 for(int i=0;i<4096;i++)if(!states[i].empty()){
   int k=states[i].size();keep++;gt+=k>27;hist[31-__builtin_clz(k)]++;
   largest=max(largest,k);
 }
 printf("K=%d A2=%d E=%d t=%.3f counts",klein,A2,defect,elapsed());for(int i=0;i<=6;i++)printf(" %lld",counts[i]);
 printf(" rows=%d >27=%d max=%d log2",keep,gt,largest);
 for(int i=0;i<32;i++)if(hist[i])printf(" %d=%d",i,hist[i]);puts("");fflush(stdout);
}
inline U maskCandidates(const Row &s,int i){
 U m=ALL;auto &b=bl[i];
 for(int j=0;j<b.k;j++){
    auto [n,t,e]=b.s[j];
    if(e==1&&a[n]!=defect){m&=roll(s.av[a[n]],h[t]);if(!m)return 0;}
 }
 return m;
}
void dfs(int i,int y,int c,const Row& s,int ndef){
 ++counts[i];
 if(i==6){
    states[y].push_back({s,c});return;
 }
 auto &b=bl[i];
 for(int r=i?0:A2;r<(i?4:A2+1);r++){
   int nr=ndef;
   for(int j=0;j<b.k;j++){
       auto [n,t,e]=b.s[j];a[n]=mul[a[t]][pw[e][r]];
       nr+=a[n]==defect;
   }
   if(nr>52)continue;
   U m=i?maskCandidates(s,i):2;
   while(m){
      int z=__builtin_ctzll(m);m&=m-1;Row u=s;
      if((++work&1048575)==0&&elapsed()>seconds){report();exit(2);}
      bool ok=true;
      for(int j=0;j<b.k;j++){
         auto [n,t,e]=b.s[j];
         int q=h[n]=(h[t]+e*z)%53;
         if(a[n]!=defect){
            U &v=u.av[a[n]];U x=1ull<<q;if(!(v&x)){ok=false;break;}v^=x;
         }
      }
      if(ok)dfs(i+1,y+(r<<(2*i)),c*53+z,u,nr);
   }
 }
}
int main(int argc,char**argv){
 if(argc<5)return 1;
 klein=atoi(argv[1]);A2=atoi(argv[2]);defect=atoi(argv[3]);seconds=atoi(argv[4]);
 for(int x=0;x<4;x++)for(int y=0;y<4;y++)mul[x][y]=klein?(x^y):(x+y)%4;
 for(int x=0;x<4;x++)for(int j=1;j<8;j++)pw[j][x]=mul[pw[j-1][x]][x];
 for(int n=2;n<=211;n++){
   int i=26;while(i>=0&&n%P[i])i--;
   if(i<0)continue;
   int m=n,e=0;while(m%P[i]==0){m/=P[i];e++;}
   auto &b=bl[i];assert(b.k<24);b.s[b.k++]={n,m,e};
 }
 Row s{};for(auto &x:s.av)x=ALL;
 if(defect)s.av[0]--;
 start=clock();dfs(0,0,0,s,!defect);report();
}
