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
 int smooth[46],wt[46],sizes[12]={18,13,12,10,9,8,6,6,5,5,4,4};
 long long ctr[30]{},sub=0,maxsub=0,ncore=0,mask=0;int depth;
 Set Mx[19];
 inline Set options(Set f,int k){
    Set a=f;for(int i=1;i<k;i++){a=a&shift(f,neg[wt[i]]);if(a.empty())return a;}return a;
 }
 void go(int i,Set f){
    ctr[i]++;
    if(i==depth){++sub;return;}
    int k=sizes[i];
    Set a=options(f,k);
    while(!a.empty()){
       int x=a.take();w[P[i+3]]=x;
       go(i+1,f-shift(Mx[k],x));
    }
 }
 void study(Set f){
    int d=0;for(int i=1;i<=30;i++){
       int q=i;for(int j=0;j<3;j++)while(q%P[j]==0)q/=P[j];
       if(q>1)continue;
       smooth[d]=i;wt[d]=h[i];d++;
       Mx[d]=Mx[d-1];Mx[d].add(h[i]);
    }
    if(d!=18)abort();
    sub=0;go(0,f);
    if(sub)++ncore;maxsub=max(maxsub,sub);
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
      if constexpr (I==2)study(g);else small<I+1>(g);
   }
 }
 void run(int r,int a,int b,int seconds){depth=3;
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
   printf("core=%lld peak=%lld count",ncore,maxsub);for(int j=0;j<=depth;j++)printf(" %lld",ctr[j]);puts("");
 }
};
int main(int argc,char** argv){
  if(argc!=6){puts("search V|C row2 min_w3 max_w3_exclusive cpu_seconds");return 1;}
  if(argv[1][0]=='V')Solver<true>().run(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]));
  else Solver<false>().run(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]));
}
