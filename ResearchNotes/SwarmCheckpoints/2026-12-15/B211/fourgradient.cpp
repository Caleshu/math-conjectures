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
 long long alltuples=0,witnesses=0,foundcore=0,changed=0;
 int lastcore[4]{},firstvec[4]{};
 bool canpack(const Set &f){
    Set rest=f;int n=0;
    while(!rest.empty()){
       Set starts=rest-shift(rest,h[2]);
       int x=starts.empty()?rest.take():starts.take();
       rest.del(x);int y=plus(x,h[2]);
       if(rest.has(y)){rest.del(y);if(++n>=8)return true;}
    }
    return false;
 }
 template<int I> bool fill(const Set &f,int prev=-1){
    ++cnt[I];
    if constexpr(I==19)return canpack(f);
    else{
       if constexpr(I>=10){
          Set t2=f&shift(f,neg[h[2]]);
          if(t2.count()<27-I)return false;
          Set t3=t2&shift(f,neg[h[3]]);
          if(t3.count()<19-I)return false;
       }
       constexpr int n=B[I];
       Set a=legal(f,n);
       if constexpr(B[I]==B[I-1]){
          for(int j=0;j<prev/L;j++)a.a[j]=0;
          a.a[prev/L]&=~((U(2)<<(prev%L))-1);
       }
       if constexpr(I==11||I==13||I>=15){
          constexpr int need=(I>=15?19:I+2)-I;
          if(a.count()<need)return false;
       }
       while(!a.empty()){
          int x=a.take();w[P[I]]=x;
          if(fill<I+1>(f-shift(templ[n],x),x))return true;
       }
       return false;
    }
 }
 struct Choice {int r[4];Set avail;};
 vector<Choice> states;
 long long localpairs,localok,consistent,cores,remaining;
 int peak;
 bool viable(int a,const vector<char>&live){
    auto &s=states[a];
    int u=s.r[0],v=s.r[1];
    int len=states.size();
    for(int i=0;i<len;i++)if(live[i]){
       const auto &x=states[i];Set f=s.avail;bool ok=true;
       for(int j=0;j<4;j++){
          int z=plus(u,x.r[j]);if(!f.has(z)){ok=false;break;}f.del(z);
       }
       if(!ok)continue;
       for(int j=0;j<len;j++)if(live[j]){
          const auto &y=states[j];
          if(plus(u,x.r[1])!=plus(v,y.r[0]))continue;
          Set g=f;int z=plus(v,y.r[1]);if(!g.has(z))continue;g.del(z);
          ++localpairs;
          if(!fill<8>(g))continue;
          ++localok;
          for(int k=0;k<len;k++)if(live[k]){
             auto &t=states[k];
             if(plus(u,x.r[2])!=plus(s.r[2],t.r[0])||plus(v,y.r[2])!=plus(s.r[2],t.r[1]))continue;
             for(int l=0;l<len;l++)if(live[l]){
                auto &w3=states[l];
                if(plus(u,x.r[3])!=plus(s.r[3],w3.r[0])||plus(v,y.r[3])!=plus(s.r[3],w3.r[1]))continue;
                if(plus(s.r[2],t.r[3])!=plus(s.r[3],w3.r[2]))continue;
                ++consistent;return true;
             }
          }
       }
    }
    return false;
 }
 void checkTransitions(){
    int n=states.size();if(n==0)return;
    peak=max(peak,n);vector<char> live(n,1);
    do{
       bool moved=false;
       for(int i=0;i<n;i++)if(live[i]&&!viable(i,live)){live[i]=0;moved=true;}
       if(!moved)break;
    }while(true);
    bool first=true;
    for(int i=0;i<n;i++)if(live[i]){
       ++remaining;if(first){++cores;first=false;}
       if(remaining<20){
          printf("candidate ");for(int j=0;j<4;j++)printf("%d ",w[P[j]]);for(int x:states[i].r)printf("%d ",x);puts("");
       }
    }
 }

 void stage11(const Set& f){
   states.clear();
   ++cnt[4];Set a=legal(f,10);
   if(a.count()<4)return;
   Set t17=a&shift(f,neg[h[12]]);
   if(t17.count()<3)return;
   Set t13=t17;
   for(int i:{14,15,16})t13=t13&shift(f,neg[h[i]]);
   if(t13.count()<2)return;
   Set t11=t13&shift(f,neg[h[18]]);
   if(t11.empty())return;
   for(int j=1;j<=10;j++){templ[j]=templ[j-1];templ[j].add(h[j]);}
   Set mc=templ[10];mc.add(h[12]);Set mb=mc;for(int i:{14,15,16})mb.add(h[i]);Set ma=mb;ma.add(h[18]);
   while(!t11.empty()){
      int u=t11.take();w[11]=u;Set g=f-shift(ma,u);cnt[5]++;
      Set b=legal(g,10);if(b.count()<3)continue;
      b=b&shift(g,neg[h[12]]);if(b.count()<2)continue;
      for(int i:{14,15,16})b=b&shift(g,neg[h[i]]);
      while(!b.empty()){
          int v=b.take();w[13]=v;Set j=g-shift(mb,v);cnt[6]++;
          Set c=legal(j,10);if(c.count()<2)continue;
          c=c&shift(j,neg[h[12]]);
          while(!c.empty()){
             int x=c.take();w[17]=x;Set k=j-shift(mc,x);cnt[7]++;
             Set d=legal(k,10);
             while(!d.empty()){
                int y=d.take();w[19]=y;Set l=k-shift(templ[10],y);alltuples++;
                if(!fill<8>(l))continue;
                ++witnesses;
                bool fresh=false,change=false;
                for(int i=0;i<4;i++)fresh|=lastcore[i]!=w[P[i]];
                if(fresh){foundcore++;for(int i=0;i<4;i++){lastcore[i]=w[P[i]];firstvec[i]=w[P[4+i]];}}
                for(int i=0;i<2;i++)change|=firstvec[i]!=w[P[4+i]];
                if(change)++changed;
                states.push_back({{u,v,x,y},l});
             }
          }
      }
   }
   checkTransitions();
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
      if(j<4)core[j].push_back(m);
   }
   Set f{{ALL-1,ALL,ALL,ALL}};
   small<0>(f);report(end);
   printf("4core=%lld valid=%lld roots=%lld varying=%lld\n",foundcore,witnesses,alltuples,changed);
   printf("peak=%d onestep=%lld fitting=%lld consistent=%lld cores=%lld available=%lld\n",peak,localpairs,localok,consistent,cores,remaining);
 }
};
int main(int argc,char** argv){
  if(argc!=6){puts("search V|C row2 min_w3 max_w3_exclusive cpu_seconds");return 1;}
  if(argv[1][0]=='V')Solver<true>().run(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]));
  else Solver<false>().run(atoi(argv[2]),atoi(argv[3]),atoi(argv[4]),atoi(argv[5]));
}
