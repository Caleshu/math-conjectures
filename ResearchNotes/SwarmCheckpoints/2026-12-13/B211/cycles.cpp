// Search colorings induced by adjacent pairs in a 424-element abelian group.
// H=A x Z_53. A is a group of order 8. x=53*r+c labels (r,c).
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cassert>
#include <vector>
#include <array>
#include <ctime>
using namespace std;
using U=uint64_t;
constexpr int N=211,L=53,R=8,M=R*L;
constexpr U ALL=(U(1)<<L)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int np=sizeof(P)/sizeof(P[0]);
constexpr int B[]={0,0,0,0,0,0,12,11,9,7,6,5,5,4,4,3,3,3,3,2,2,2,2,2,2,2,2};
struct S{
 U a[R];
 inline bool has(int x)const{return (a[x/L]>>(x%L))&1;}
 inline void add(int x){a[x/L]|=U(1)<<(x%L);}
 inline void del(int x){a[x/L]&=~(U(1)<<(x%L));}
 inline S operator&(const S&f)const{S g;for(int i=0;i<R;i++)g.a[i]=a[i]&f.a[i];return g;}
 inline S operator|(const S&f)const{S g;for(int i=0;i<R;i++)g.a[i]=a[i]|f.a[i];return g;}
 inline S operator-(const S&f)const{S g;for(int i=0;i<R;i++)g.a[i]=a[i]&~f.a[i];return g;}
 inline int count()const{int n=0;for(U x:a)n+=__builtin_popcountll(x);return n;}
 inline bool empty()const{U z=0;for(U x:a)z|=x;return !z;}
 inline int take(){for(int i=0;i<R;i++)if(a[i]){int x=__builtin_ctzll(a[i]);a[i]&=a[i]-1;return i*L+x;}return -1;}
 inline int first() const{for(int i=0;i<R;i++)if(a[i])return i*L+__builtin_ctzll(a[i]);return -1;}
 inline void above(int x){for(int i=0;i<x/L;i++)a[i]=0;a[x/L]&=~((U(2)<<(x%L))-1);}
};
template<int mode> struct Solver{
 int sum[M][M],neg[M],order[M],h[N+1]{},w[N+1]{},u;
 vector<int> core[4];
 S closed[M],templ[13],adj11,adj13;
 int prev[M],next[M];
 long long cnt[28]{};
 int wlo,whi,seconds;
 int component[M],coord[M],ord;
 vector<int> support[4];
 vector<array<int,R>> sym;
 void setupSym(){
   array<int,R> perm{};
   for(int r=0;r<R;r++)perm[r]=r;
   do {
     if(perm[u/L]!=u/L)continue;
     bool good=true;
     for(int x=0;x<R;x++)for(int y=0;y<R;y++)if(perm[addr(x,y)]!=addr(perm[x],perm[y]))good=false;
     if(good)sym.push_back(perm);
   }while(next_permutation(perm.begin()+1,perm.end()));
   ord=order[u];fill(component,component+M,-1);
   int j=0;
   for(int x=0;x<M;x++)if(component[x]<0){
      int y=x;for(int t=0;t<ord;t++){component[y]=j;coord[y]=t;y=next[y];}j++;
   }
   for(int k=0;k<4;k++) {
      support[k].push_back(1);
      for(int i=0;i<=k;i++)for(int n:core[i])support[k].push_back(n);
   }
 }
 template<int I> inline bool canon(){
    for(const auto &p:sym){
      for(int j=0;j<=I;j++){
        int r=w[P[j]]/L;
        if(p[r]<r)return false;
        if(p[r]>r)break;
      }
    }
    return true;
 }
 template<int I> bool parity(){
   int origin[4]={-1,-1,-1,-1},mixed=-1,lo=ord,hi=0;
   for(int n:support[I]){
     int x=h[n],c=component[x],t=coord[x];
     if(origin[c]<0)origin[c]=t;
     else if((t-origin[c])&1){
        if(mixed<0)mixed=c;
        else if(mixed!=c)return false;
        int d=t-origin[c];if(d<0)d+=ord;
        lo=min(lo,d);hi=max(hi,d);
     }
   }
   if(mixed<0||lo==hi)return true;
   for(int n:support[I]){
     int x=h[n];if(component[x]!=mixed)continue;
     int d=coord[x]-origin[mixed];if(d<0)d+=ord;
     if(!(d&1)&&lo<d&&d<hi)return false;
   }
   return true;
 }
 clock_t started;
 double time(){return double(clock()-started)/CLOCKS_PER_SEC;}
 void report(int j){
    printf("group=%d u=%d (%d,%d) ord=%d i=%d t=%.2f : ",mode,u,u/L,u%L,order[u],j,time());
    for(int i=0;i<28;i++){if(!cnt[i])break;printf("%lld ",cnt[i]);}puts("");fflush(stdout);
 }
 static constexpr int addr(int x,int y){
   if constexpr(mode==0)return (x+y)&7;
   if constexpr(mode==1)return ((x+y)&3)|((x^y)&4);
   return x^y;
 }
 static constexpr int invr(int x){
   if constexpr(mode==0)return (-x)&7;
   if constexpr(mode==1)return ((-x)&3)|(x&4);
   return x;
 }
 inline S shift(const S&f,int x)const{
   S g;int r=invr(x/L),s=x%L;
   for(int i=0;i<R;i++){U z=f.a[addr(i,r)];g.a[i]=((z<<s)&ALL)|(z>>(L-s));}return g;
 }
 inline S legal(const S&f,int b)const{
   S g=f;for(int i=2;i<=b;i++){g=g&shift(f,neg[h[i]]);if(g.empty())break;}return g;
 }
 void verify(){
   S a{};
   for(int i=1;i<=N;i++){
      int v=0,m=i;
      for(int p:P)while(m%p==0){m/=p;v=sum[v][w[p]];}
      if(m!=1||a.has(v)){fprintf(stderr,"Invalid at %d\n",i);abort();}
      a=a|closed[v];
   }
   report(w[2]);printf("FOUND\n");for(int p:P)printf("%d:%d ",p,w[p]);puts("");exit(0);
 }
 void finish(S f){
   // Get maximum independent set of free paths and cycles.
   int i=27;
   while(!f.empty()){
      S starts=f-shift(f,u);int x=starts.empty()?f.first():starts.first();
      w[P[i++]]=x;if(i==np)verify();f=f-closed[x];
   }
 }
 template<int I>void tail(const S&f,int last=-1){
    ++cnt[I];
    if constexpr(I==27)finish(f);
    else{
       constexpr int b=B[I];
       if constexpr(I>=9&&I<19){
          S t=f&shift(f,neg[h[2]]);
          if(t.count()<27-I)return;
          if((t&shift(f,neg[h[3]])).count()<19-I)return;
       }
       S a=legal(f,b);
       if constexpr(B[I-1]==b)a.above(last);
       constexpr int need=I>=19?27-I:(I>=15?19-I:(I==11||I==13?2:1));
       if constexpr(need>=2)if(a.count()<need)return;
       while(!a.empty()){
          int x=a.take();w[P[I]]=x;
          tail<I+1>(f-shift(templ[b],x),x);
       }
    }
 }
 void stage13(const S&f,const S&mask){
   ++cnt[5];S a=legal(f,12);
   if(a.count()<2)return;
   for(int i:{14,15,16})a=a&shift(f,neg[h[i]]);
   while(!a.empty()){
      int x=a.take(),y=sum[x][x];if(!f.has(y))continue;
      w[13]=x;tail<6>(f-shift(mask,x)-closed[y]);
   }
 }
 void stage11(const S&f){
   ++cnt[4];S a=legal(f,10);
   if(a.count()<4)return;
   for(int i:{12,14,15,16,18})a=a&shift(f,neg[h[i]]);
   if(a.empty())return;
   adj11={};adj13={};
   for(int i=1;i<=18;i++)if(i!=11&&i!=13&&i!=17){
      adj11=adj11|closed[h[i]];if(i<=16)adj13=adj13|closed[h[i]];
   }
   for(int i=1;i<=10;i++)templ[i]=templ[i-1]|closed[h[i]];
   while(!a.empty()){
      int x=a.take(),y=sum[x][x];if(!f.has(y))continue;
      w[11]=h[11]=x;
      templ[11]=templ[10]|closed[x];templ[12]=templ[11]|closed[h[12]];
      stage13(f-shift(adj11,x)-closed[y],adj13|closed[x]);
   }
 }
 template<int I>void small(const S&f){
   ++cnt[I];constexpr int p=P[I];
   int low=I?0:wlo,high=I?M:whi;
   for(int x=low;x<high;x++){
     if constexpr(!I){
        if(!u||order[x]<8||(!(u%L)&&x%L>1)||x%L>26)continue;
        if(x%53<2)report(x);if(time()>seconds){report(x);exit(2);}
     }
     if(!f.has(x))continue;
     S g=f;w[p]=x;bool ok=true;
     if constexpr(I<2)if(!canon<I>())continue;
     for(int n:core[I]){
       int y=sum[x][h[n/p]];
       if(!g.has(y)){ok=false;break;}
       h[n]=y;g.del(y);g.del(next[y]);g.del(prev[y]);
     }
     if(!ok)continue;
     if(ord>=106&&!parity<I>())continue;
     if constexpr(I==3)stage11(g);else small<I+1>(g);
   }
 }
 void run(int du,int lo,int hi,int secs){
   started=clock();u=du;wlo=lo;whi=hi;seconds=secs;
   for(int x=0;x<M;x++){
      for(int y=0;y<M;y++)sum[x][y]=addr(x/L,y/L)*L+(x%L+y%L)%L;
      neg[x]=invr(x/L)*L+(L-x%L)%L;
   }
   for(int x=0;x<M;x++){
      int y=x;order[x]=1;while(y){y=sum[x][y];++order[x];}
      next[x]=sum[x][u];prev[x]=sum[x][neg[u]];
      closed[x]={};closed[x].add(x);closed[x].add(next[x]);closed[x].add(prev[x]);
   }
   if(order[u]%2||order[u]<=2)abort();
   for(int m=2;m<=N;m++){
      int j=0;for(int i=0;i<np;i++)if(m%P[i]==0)j=i;
      if(j<4)core[j].push_back(m);
   }
   setupSym();
   S f;for(auto &z:f.a)z=ALL;
   small<0>(f-closed[0]);report(whi);
 }
};
int main(int argc,char**argv){
  if(argc!=6){printf("usage pair group u minw2 maxw2 cpu_seconds\n");return 1;}
  int m=atoi(argv[1]),d=atoi(argv[2]),a=atoi(argv[3]),b=atoi(argv[4]),s=atoi(argv[5]);
  if(m==0){static Solver<0>x;x.run(d,a,b,s);}
  if(m==1){static Solver<1>x;x.run(d,a,b,s);}
  if(m==2){static Solver<2>x;x.run(d,a,b,s);}
}
