// Necessary local condition for an arbitrary four-coloring in the fibers of Y.
#include <array>
#include <numeric>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <ctime>
#include <cassert>
using namespace std;
using U=uint64_t;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr int N=211,C=53,K=640;
constexpr U MASK=(1ull<<53)-1;
struct State{
 U full;
 unsigned char num[53],m[53][4];
};
struct Slot{int n,m,e;};
struct Block{Slot s[24];int k;};
Block block[27];
int w[27],h[212],gg[212][212];
long long cnt[28],ready[28],bad[28],large[28],tries,evaluated;
int lo,up,last,first,limit,tlimit,display;
clock_t started;
double elapsed(){return double(clock()-started)/CLOCKS_PER_SEC;}
void report(int j){
  printf("up to=%d second=%d t=%.2f nodes=%lld\n",P[last-1],j,elapsed(),tries);
  for(int i=0;i<=last;i++){
     if(!cnt[i])continue;
     printf("%d cnt=%lld keep=%lld timeout=%lld\n",i?P[i-1]:1,cnt[i],ready[i],large[i]);
  }
  fflush(stdout);
}
struct Vertex{int a,b;};
struct Graph{
 Vertex vert[K];int n=0;
 unsigned short adj[K][K],deg[K];unsigned char color[K];int cur,budget;
 inline bool adjacent(Vertex x,Vertex y){
    return max(x.a*y.b,x.b*y.a)<=211*gg[x.a][y.a]*gg[x.b][y.b];
 }
 void add(Vertex v){
    int k=n++;vert[k]=v;deg[k]=0;
    for(int j=0;j<k;j++)if(adjacent(vert[j],v)){
       adj[j][deg[j]++]=k;adj[k][deg[k]++]=j;
    }
 }
 void unroll(int base){
    while(n>base){
       --n;for(int k=0;k<deg[n];k++){int j=adj[n][k];assert(adj[j][deg[j]-1]==n);--deg[j];}
    }
 }
 int stk[K*4],ptr=0;
 bool paint(int x,int c){
    stk[ptr++]=x*8+color[x];color[x]=0;
    for(int k=0;k<deg[x];k++){
       int j=adj[x][k];if(color[j]&c){
          if(color[j]==c)return false;
          stk[ptr++]=j*8+color[j];color[j]^=c;
          if(!(color[j]&(color[j]-1)))if(!paint(j,color[j]))return false;
       }
    }
    return true;
 }
 bool feasible(int choices){
    if(++cur>budget)return true;
    int x=-1,score=-1;
    for(int i=0;i<n;i++)if(color[i] && deg[i]>=3){
       int d=deg[i]+(color[i]!=7)*1024;
       if(d>score){x=i;score=d;}
    }
    if(x<0)return true;
    int prev=ptr;
    for(int b=(choices&color[x]);b;b&=b-1){
       if(paint(x,b&-b)&&feasible(min(7,choices*2+1)))return true;
       while(ptr>prev){int j=stk[--ptr];color[j>>3]=j&7;}
    }
    return false;
 }
 bool check(int i){
    if(i<first)return true;
    fill(color,color+n,7);ptr=cur=0;budget=limit;
    bool answer=feasible(1);tries+=cur;
    if(cur>budget)++large[i];
    return answer;
 }
} g;
inline U roll(U z,int k){return ((z>>k)|(z<<(53-k)))&MASK;}
void dfs(int i,const State& st){
   ++cnt[i];
   if((++evaluated&32767)==0&&elapsed()>tlimit){report(w[1]);exit(2);}
   if(!g.check(i)){bad[i]++;return;}
   ++ready[i];
   if(i==last){
      if(display-->0){for(int j=0;j<i;j++)printf("%d ",w[j]);printf(" | %d\n",g.n);}
      return;
   }
   U v=MASK;
   if(!i)v=2;
   if(i==1)v=((1ull<<up)-1)&~((1ull<<lo)-1);
   if(i&&N/P[i]==N/P[i-1])v&=MASK<<w[i-1];
   const auto &b=block[i];
   for(int j=0;j<b.k;j++)if(b.s[j].e==1)v&=~roll(st.full,h[b.s[j].m]);
   while(v){
      int x=__builtin_ctzll(v);v&=v-1;w[i]=x;State a=st;bool ok=true;
      Vertex newv[72];int nv=0;
      for(int j=0;j<b.k;j++){
         auto [n,m,e]=b.s[j];int y=(h[m]+e*x)%53,c=a.num[y];h[n]=y;
         if(c==4){ok=false;break;}
         for(int k=0;k<c;k++)if(gg[n][a.m[y][k]]==1)newv[nv++]={n,a.m[y][k]};
         a.m[y][c]=n;a.num[y]++;if(c==3)a.full|=1ull<<y;
      }
      if(ok){
          int n0=g.n;for(int j=0;j<nv;j++){g.add(newv[j]);g.add({newv[j].b,newv[j].a});}
          dfs(i+1,a);g.unroll(n0);
      }
   }
}
int main(int argc,char**argv){
 if(argc!=8)return 1;
 lo=atoi(argv[1]);up=atoi(argv[2]);last=atoi(argv[3]);first=atoi(argv[4]);limit=atoi(argv[5]);tlimit=atoi(argv[6]);display=atoi(argv[7]);
 for(int i=1;i<=N;i++)for(int j=1;j<=N;j++)gg[i][j]=gcd(i,j);
 for(int n=2;n<=N;n++){
   int i=26;while(i>=0&&n%P[i])i--;
   if(i<0)continue;
   int m=n,e=0;while(m%P[i]==0){m/=P[i];e++;}
   auto &b=block[i];b.s[b.k++]={n,m,e};
 }
 State a{};a.num[0]=1;a.m[0][0]=1;
 started=clock();dfs(0,a);report(up);
}
