// Prime-weight search for the length 211 cascade in a group of order 212.
// Element 53*r+s represents (r,s) in H x Z_53. H is Z_4 or F_2^2.
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cassert>
#include <vector>
#include <algorithm>
using namespace std;
using U = uint64_t;
constexpr int N = 211, M = 212, L=53;
constexpr U ALL = (U(1)<<L)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int np = sizeof(P)/sizeof(P[0]);
constexpr int B[]={0,0,0,0,0,0,12,11,9,7,6,5,5,4,4,3,3,3,3,2,2,2,2,2,2,2,2};
struct Set {
 U a[4];
 inline bool has(int x) const {return (a[x/L]>>(x%L))&1;}
 inline void add(int x) {a[x/L]|=U(1)<<(x%L);}
 inline void del(int x) {a[x/L]&=~(U(1)<<(x%L));}
 inline int count() const {return __builtin_popcountll(a[0])+__builtin_popcountll(a[1])+__builtin_popcountll(a[2])+__builtin_popcountll(a[3]);}
 inline bool empty() const {return !(a[0]|a[1]|a[2]|a[3]);}
 inline Set operator&(const Set& b) const {return {{a[0]&b.a[0],a[1]&b.a[1],a[2]&b.a[2],a[3]&b.a[3]}};}
 inline Set operator-(const Set& b) const {return {{a[0]&~b.a[0],a[1]&~b.a[1],a[2]&~b.a[2],a[3]&~b.a[3]}};}
 inline int take() {for(int r=0;r<4;r++)if(a[r]) {int s=__builtin_ctzll(a[r]);a[r]&=a[r]-1;return r*L+s;}return -1;}
};
template<bool klein> struct Solver{
 int w[212]{}, mult[M][M], neg[M], h[212]{};
 uint64_t cnt[28]{};
 vector<int> core[6];
 int row,begin,end;
 double limit; clock_t start;
 Set templ[13]{}, cof11{}, cof13{};
 inline int plus(int a,int b)const{return mult[a][b];}
 static constexpr int addr(int x,int y){return klein?(x^y):((x+y)&3);}
 static constexpr int subr(int x,int y){return klein?(x^y):((x-y)&3);}
 inline Set shift(const Set &f,int w) const {
   int r=w/L, s=w%L;Set ans{};
   for(int i=0;i<4;i++){U src=f.a[subr(i,r)];ans.a[i]=((src<<s)&ALL)|(src>>(L-s));}
   return ans;
 }
 inline Set legal(const Set& f,int i,int lo=1)const{
    Set a=f;
    for(int j=2;j<=i;j++){a=a&shift(f,neg[h[j]]);if(a.empty())return a;}
    return a;
 }
 double elapsed(){return (double)(clock()-start)/CLOCKS_PER_SEC;}
 void report(int j){
   printf("H=%s r2=%d j=%d t=%.3f counts",klein?"V":"C",row,j,elapsed());
   for(int i=0;i<=19;i++)printf(" %llu",(unsigned long long)cnt[i]);
   puts("");fflush(stdout);
 }
 void check(){
   Set used{};
   for(int i=1;i<=N;i++){
      int m=i,v=0;
      for(int p:P)while(m%p==0){m/=p;v=plus(v,w[p]);}
      if(m!=1||used.has(v)){fprintf(stderr,"Invalid certificate at %d\n",i);abort();}
      used.add(v);
   }
   printf("FOUND H=%s\n",klein?"V":"C");
   for(int p:P)printf("%d:%d ",p,w[p]);puts("");
   for(int i=0;i<M;i++)if(!used.has(i))printf("gap %d\n",i);
   report(w[3]);exit(0);
 }
 void finish(Set f){
    // The edges w -> w+w_2 form paths, since 37 free vertices cannot contain a whole cycle.
    int i=19, d=w[2],md=neg[d];
    Set starts=f-shift(f,d);
    while(!starts.empty()){
       int x=starts.take();
       while(f.has(x) && f.has(plus(x,d))){
          w[P[i++]]=x;
          f.del(x);x=plus(x,d);f.del(x);x=plus(x,d);
          if(i==27){while(i<np)w[P[i++]]=f.take();check();}
       }
    }
 }
  int survive=0,opened=0;
 uint64_t ways[14]{},total=0;
 struct Move{int n,p[12];};
 void relax(Set f){
    ++opened;
    int const ks[]={12,11,9,7,6,5,4,3,2};
    int const rs[]={1,1,1,1,1,2,2,4,8};
    Move mv[9][112];int sizes[9]{},acc=0;
    int index[212],d=0;
    for(int i=0;i<M;i++)if(f.has(i))index[i]=d++;
    if(d!=112)abort();
    for(int i=0;i<9;i++){
       Set a=legal(f,ks[i]);acc+=rs[i];
       if(a.count()<acc){ways[i]++;return;}
       while(!a.empty()){
          int x=a.take();auto &z=mv[i][sizes[i]++];
          z.n=ks[i];for(int j=1;j<=z.n;j++)z.p[j-1]=index[plus(x,h[j])];
       }
    }
    int c[112]{},u[112];
    for(int t=0;t<1000;t++){
       ++total;
       for(int &x:u)x=-1;
       int val=0;
       for(int i=0;i<9;i++){
          int best=1<<28,id=-1;
          for(int j=0;j<sizes[i];j++){
             auto &z=mv[i][j];
             int q=0;for(int l=0;l<z.n;l++)q+=c[z.p[l]];
             if(q<best){id=j;best=q;if(!q)break;}
          }
          val+=rs[i]*best;
          auto &z=mv[i][id];for(int l=0;l<z.n;l++)u[z.p[l]]+=rs[i];
       }
       for(int j=0;j<d;j++)val-=c[j];
       if(val>0){ways[9+(t>10)+(t>50)+(t>200)]++;return;}
       for(int j=0;j<d;j++)c[j]=max(0,c[j]+u[j]);
    }
    ++survive;
    if(survive<4){
      printf("potential ");for(int j=0;j<6;j++)printf("%d ",w[P[j]]);puts("");fflush(stdout);
    }
 }

 template<int I> void tail(const Set &f,int prev=-1){
    ++cnt[I];
    if constexpr(I==19){finish(f);}
    else{
       if constexpr (I>=10){
          Set t2=f&shift(f,neg[h[2]]);
          if(t2.count()<27-I)return;
          Set t3=t2&shift(f,neg[h[3]]);
          if(t3.count()<19-I)return;
       }
       constexpr int n=B[I];
       Set a=legal(f,n);
       if constexpr(B[I]==B[I-1]){
          for(int j=0;j<prev/L;j++)a.a[j]=0;
          a.a[prev/L]&=~((U(2)<<(prev%L))-1);
       }
       if constexpr(I==11||I==13||I>=15) {
          constexpr int need=(I>=15?19:I+2)-I;
          if(a.count()<need)return;
       }
       while(!a.empty()){
          int x=a.take();w[P[I]]=x;
          tail<I+1>(f-shift(templ[n],x),x);
       }
    }
 }
 void stage13(const Set& f){
   ++cnt[5];
   Set a=legal(f,12);
   // Both 13 and 17 have all twelve cofactors.
   if(a.count()<2)return;
   for(int i:{14,15,16})a=a&shift(f,neg[h[i]]);
   while(!a.empty()){
      int x=a.take(),y=plus(x,x);
      if(!f.has(y))continue;
      Set g=f-shift(cof13,x); g.del(y); w[13]=x;
      relax(g);
   }
 }
 void stage11(const Set& f){
   ++cnt[4];
   Set a=legal(f,10);
   if(a.count()<4)return;
   for(int i:{12,14,15,16,18})a=a&shift(f,neg[h[i]]);
   if(a.empty())return;
   cof11={};cof13={};
   for(int i=1;i<=18;i++)if(i!=11&&i!=13&&i!=17){cof11.add(h[i]);if(i<=16)cof13.add(h[i]);}
   for(int i=1;i<=10;i++){templ[i]=templ[i-1];templ[i].add(h[i]);}
   while(!a.empty()){
      int x=a.take(),y=plus(x,x);
      if(!f.has(y))continue;
      Set g=f-shift(cof11,x);g.del(y); w[11]=h[11]=x;
      cof13.add(x);
      templ[11]=templ[10];templ[11].add(x);
      templ[12]=templ[11];templ[12].add(h[12]);
      stage13(g);cof13.del(x);
   }
 }
 template<int I> void small(const Set &f) {
   ++cnt[I];
   constexpr int p=P[I];
   int low=I==0?row*L+1:(I==1?begin:0), high=I==0?low+1:(I==1?end:M);
   for(int x=low;x<high;x++) {
      if constexpr(I==1){if(elapsed()>limit){report(x);exit(2);}}
      if(!f.has(x))continue;
      Set g=f;w[p]=x;bool valid=true;
      for(int n:core[I]){int y=plus(x,h[n/p]);if(!g.has(y)){valid=false;break;}h[n]=y;g.del(y);}
      if(!valid) continue;
      if constexpr (I==3)stage11(g);else small<I+1>(g);
   }
 }
 void run(int r,int a,int b,int seconds){
   row=r;begin=a;end=b;limit=seconds;start=clock();
   for(int x=0;x<M;x++){
      neg[x]=subr(0,x/L)*L+(L-x%L)%L;
      for(int y=0;y<M;y++)mult[x][y]=addr(x/L,y/L)*L+(x%L+y%L)%L;
   }
   for(int m=2;m<=N;m++){
      int j=0;for(int i=0;i<np;i++)if(m%P[i]==0)j=i;
      if(j<6)core[j].push_back(m);
   }
   Set f{{ALL-1,ALL,ALL,ALL}};
   small<0>(f);report(end);
   printf("relax input=%d remain=%d work=%llu counts",opened,survive,total);for(int i=0;i<13;i++)printf(" %llu",ways[i]);puts("");
 }
};
int main(int argc,char** argv){
  if(argc!=6){puts("search V|C row2 min_w3 max_w3_exclusive cpu_seconds");return 1;}
  if(argv[1][0]=='V')Solver<true>().run(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]));
  else Solver<false>().run(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]));
}
