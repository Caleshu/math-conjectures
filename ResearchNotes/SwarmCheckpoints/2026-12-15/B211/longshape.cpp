// Long-cycle packings in R x C53. The fixed shape is {0,u,...,(q-1)u} with u=(step,1).
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <cstdlib>
#include <cassert>
#include <array>
#include <vector>
#include <algorithm>
using namespace std;
using U=uint64_t;
constexpr U ALL=(1ull<<53)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
struct Entry{int n,t,e;};
struct Block{Entry a[24];int k;};
Block blocks[27];
int mode,q,R,S,K,step,H,lim,upto,r[212],y[212],sub[12],col[12],phase[12],pl[12][12],mm[8][12],d[5];
int span[4096],nxt[4096][12];
long long nodes[28],possible[28],tests;
clock_t started;
double elapsed(){return double(clock()-started)/CLOCKS_PER_SEC;}
struct Columns{
 int count[4],p[4],bad;
 bool insert(int w){
   int c=col[w],a=phase[w];
   if(!count[c])p[c]=a;
   else if(p[c]!=a){
      if(bad>=0&&bad!=c)return false;
      bad=c;
   }
   return ++count[c]<=K-(bad==c);
 }
};
struct State{U free[12];};
struct Node{int child[12]{};};
vector<Node> trie;
int addr(int a,int b){
 if(mode==0||mode==4||mode==6||mode==8)return (a+b)%R;
 if(mode==1||mode==2||mode==7)return ((a+b)&3)|((a^b)&4);
 if(mode==3)return a^b;
 return ((a^b)&3)+4*((a/4+b/4)%3);
}
void report(const char* name){
 printf("mode=%d R=%d q=%d u=%d K=%d %s t=%.3f tries=%lld trie=%zu ",mode,R,q,step,K,name,elapsed(),tests,trie.size());
 for(int i=0;i<=upto;i++)printf("%d:%lld/%lld ",i?P[i-1]:1,nodes[i],possible[i]);puts("");fflush(stdout);
}
inline U roll(U a,int w){return ((a>>w)|(a<<(53-w)))&ALL;}
void init(){
 q=(mode==4||mode==5||mode>=8)?3:2;
 R=q*4;S=mode>=6?2:4;K=212/S;H=R/S;
 int st[]={4,2,4,1,4,4,2,1,2,5};step=st[mode];
 for(int i=0;i<R;i++)for(int j=0;j<R;j++){
    int z=pl[i][j]=addr(i,j);if(!z)sub[i]=j;
 }
 for(int i=0;i<R;i++)for(int j=1;j<=7;j++)mm[j][i]=pl[mm[j-1][i]][i];
 fill(col,col+R,-1);
 int c=0;for(int i=0;i<R;i++)if(col[i]<0){
    int a=i;for(int j=0;j<H;j++){
       assert(col[a]==-1);col[a]=c;phase[a]=j%q;a=pl[a][step];
    }
    assert(a==i);c++;
 }
 assert(c==S);
 for(int j=1-q;j<q;j++)d[j+2]=j<0?sub[mm[-j][step]]:mm[j][step];
 for(int u=0;u<(1<<R);u++){
    span[u]=__builtin_popcount(u);
    for(int a=0;a<R;a++){
       int v=u,b=a;
       while(b){for(int t=u;t;t&=t-1)v|=1<<pl[b][__builtin_ctz(t)];b=pl[b][a];}
       nxt[u][a]=v;
    }
 }
}
bool setupRow(int i,int a,Columns &c){
 auto &b=blocks[i];
 for(int j=0;j<b.k;j++){
     auto [n,t,e]=b.a[j];r[n]=pl[r[t]][mm[e][a]];if(!c.insert(r[n]))return false;
 }
 return true;
}
// The earlier rows are independent of all column coordinates.
int build(int i,int group,const Columns &c){
 if(i==4&&span[group]<=2)return 0; // 68 smooth positions cannot inject into C106
 if(i==6){if(span[group]<=4)return 0;return 1;} // SixAxes.md
 Node z;bool keep=false;
 for(int a=0;a<R;a++){
    Columns u=c;if(!setupRow(i,a,u))continue;
    z.child[a]=build(i+1,nxt[group][a],u);
    if(z.child[a])keep=true;
 }
 if(!keep)return 0;
 trie.push_back(z);return int(trie.size())-1;
}
inline void forbid(State& s,int a,int b){
 for(int j=1-q;j<q;j++){
    int w=b+j;if(w<0)w+=53;if(w>=53)w-=53;
    s.free[pl[a][d[j+2]]]&=~(1ull<<w);
 }
}
void dfs(int i,int node,const Columns &cols,const State &s){
 nodes[i]++;
 if(i==upto){
    if(nodes[i]<4){printf("candidate ");for(int j=0;j<i;j++)printf("%d.%d ",r[P[j]],y[P[j]]);puts("");fflush(stdout);}
    return;
 }
 auto &b=blocks[i];
 for(int a=0;a<R;a++){
    int nn=i<6?trie[node].child[a]:1;
    if(!nn)continue;
    Columns c=cols;if(!setupRow(i,a,c))continue;
    U v=i?ALL:((1ull<<27)-1);
    for(int j=0;j<b.k&&v;j++){
       auto [n,t,e]=b.a[j];if(e==1)v&=roll(s.free[r[n]],y[t]);
    }
    if(i>=7&&211/P[i]==211/P[i-1]){
       int x=r[P[i-1]];if(a<x)continue;if(a==x)v&=ALL<<(y[P[i-1]]+1);
    }
    while(v){
       if((++tests&524287)==0&&elapsed()>lim){report("LIMIT");exit(2);}
       int w=__builtin_ctzll(v);v&=v-1;State t=s;bool valid=true;
       for(int j=0;j<b.k;j++){
          auto [n,k,e]=b.a[j];int x=y[n]=(y[k]+e*w)%53;
          if(!(t.free[r[n]]&(1ull<<x))){valid=false;break;}
          forbid(t,r[n],x);
       }
       if(valid){possible[i+1]++;dfs(i+1,nn,c,t);}
    }
 }
}
int main(int argc,char**argv){
 if(argc!=5)return 1;
 int first=atoi(argv[1]),last=atoi(argv[2]);upto=atoi(argv[3]);lim=atoi(argv[4]);assert(upto>=6&&upto<=27&&first>=0&&last<10);
 for(int n=2;n<=211;n++){
    int i=26;while(i>=0&&n%P[i])i--;if(i<0)continue;
    int t=n,e=0;while(t%P[i]==0){t/=P[i];e++;}
    auto &b=blocks[i];assert(b.k<24);b.a[b.k++]={n,t,e};
 }
 for(mode=first;mode<=last;mode++){
    started=clock();init();trie.clear();trie.resize(2);
    fill(nodes,nodes+28,0);fill(possible,possible+28,0);tests=0;
    Columns c{};c.bad=-1;bool ok=c.insert(0);assert(ok);
    int root=build(0,1,c);State s{};for(auto &x:s.free)x=ALL;forbid(s,0,0);
    if(root)dfs(0,root,c,s);report("DONE");
 }
}
