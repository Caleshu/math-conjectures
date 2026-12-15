// Arithmetic translates packed into a four-by-53 rectangular torus.
// The case with two endpoint phases in both directions.
#include <cstdio>
#include <algorithm>
#include <ctime>
#include <cstdint>
#include <cassert>
#include <cstdlib>
using namespace std;
using U=uint64_t;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr U ALL=(1ull<<53)-1;
struct State{U free[8];};
struct Entry{int n,t,e;};struct Block{int k;Entry a[24];};
int a,b,x0,baseY;
int x[212],y[212],phase[8],lim,first,last,upto;
long long trials,nodes[28],pass[28];
Block blocks[27];
clock_t start;
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
inline U roll(U v,int x){return ((v>>x)|(v<<(53-x)))&ALL;}
void report(const char *name){
 printf("%s a=%d b=%d pos=%d,%d t=%.3f tries=%lld ",name,a,b,x0,baseY,elapsed(),trials);
 for(int j=0;j<=upto;j++){if(!nodes[j])break;printf("%d:%lld ",j?P[j-1]:1,nodes[j]);}
 puts("");fflush(stdout);
}
void dfs(int i,const State& s){
 ++nodes[i];
 if(i==upto){
    if(nodes[i]<4){report("candidate");for(int k=0;k<i;k++)printf("%d.%d ",x[P[k]],y[P[k]]);puts("");}
    return;
 }
 auto &c=blocks[i];
 for(int u=0;u<8;u++){
    int t=phase[(x0+u)&7]^phase[x0];
    if(i>=7&&211/P[i]==211/P[i-1]&&u<x[P[i-1]])continue;
    U m=ALL;
    if(i>=7&&211/P[i]==211/P[i-1]&&u==x[P[i-1]])m&=ALL<<(y[P[i-1]]+1);
    for(int j=0;j<c.k&&m;j++){
       auto [n,k,e]=c.a[j];
       int ix=x[n]=(x[k]+u*e)&7, row=(ix+x0)&7;
       if(phase[row]!=(phase[(x[k]+x0)&7]^(t&(e&1)))){m=0;break;}
       if(e==1)m&=roll(s.free[row],(y[k]+baseY)%53);
    }
    while(m){
       if((++trials&1048575)==0&&elapsed()>lim){report("LIMIT");exit(2);}
       int v=__builtin_ctzll(m);m&=m-1;
       State l=s;bool ok=true;
       for(int j=0;j<c.k;j++){
           auto [n,k,e]=c.a[j];int iy=y[n]=(y[k]+v*e)%53;
           U mask=1ull<<((iy+baseY)%53);U& f=l.free[(x0+x[n])&7];
           if(!(f&mask)){ok=false;break;}f^=mask;
       }
       if(ok)dfs(i+1,l);
    }
 }
}
int main(int argc,char**argv){
 if(argc!=5)return 1;
 first=atoi(argv[1]);last=atoi(argv[2]);upto=atoi(argv[3]);lim=atoi(argv[4]);assert(first>=1&&first<=last&&last<=51&&upto<=27);
 for(int n=2;n<=211;n++){
   int i=26;while(i>=0&&n%P[i])i--;
   if(i<0)continue;
   int m=n,e=0;while(m%P[i]==0){m/=P[i];e++;}
   auto &c=blocks[i];assert(c.k<24);c.a[c.k++]={n,m,e};
 }
 start=clock();
 for(a=1;a<=2;a++)for(b=first;b<=last;b++){
   State s{};int count=0;fill(phase,phase+8,-1);
   for(int i=0;i<8;i++)for(int j=0;j<106;j++){
      int r=i%2,t=j%2;
      bool inX=r?(i/2>=a&&i/2<3):i/2<a;
      bool inY=t?(j/2>=b&&j/2<52):j/2<b;
      if((r==t)?(inX&&!inY):(!inX&&inY)){
         assert(phase[i]<0||phase[i]==t);phase[i]=t;
         U z=1ull<<(j%53);assert(!(s.free[i]&z));s.free[i]|=z;count++;
      }
   }
   assert(count==211);
   for(x0=0;x0<8;x0++)for(U z=s.free[x0];z;z&=z-1){
      baseY=__builtin_ctzll(z);State t=s;t.free[x0]^=1ull<<baseY;
      dfs(0,t);
   }
 }
 report("DONE");
}
