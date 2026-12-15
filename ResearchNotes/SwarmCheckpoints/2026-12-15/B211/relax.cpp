// Four-color spectral triples of order at most four. E relaxed and clique completion required elsewhere.
#include <array>
#include <vector>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <algorithm>
#include <cassert>
using namespace std;
using B=uint32_t;
using M=uint64_t;
constexpr int C=53,N=211;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int np=sizeof(P)/sizeof(P[0]);
struct Entry{int n,rest,e;};
struct State{uint16_t f[C],chosen[C];int8_t n[C];int ex=-1;};
template<bool binary> struct Solver{
 static constexpr int R=16;
 static constexpr B ALL=B((M(1)<<R)-1);
 B avail[65536]{},ok[R],pre[8][R][R/8][256],less[R][1];
 M stabilizer[R]{},smaller[R]{};
 int add[R][R],mul[8][R],minus[R],hc[N+1]{},hr[N+1]{};
 vector<Entry> block[27];
 unsigned long long totals[28]{},tries=0;
 clock_t start;double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
 int seconds,first,last,splitlo,splithi;
 void report(const char *kind,int i) {
   printf("%s %s r2=%d c3=%d t=%.3f nodes=%llu ",binary?"V":"C",kind,hr[2],i,elapsed(),tries);
   for(int j=0;j<=27;j++){if(!totals[j])break;printf("%d:%llu ",P[j],totals[j]);}puts("");fflush(stdout);
 }
 static int plusr(int a,int b){
   return ((a+b)&3)|(((a&12)+(b&12))&12);
 }
 static bool compatible(int r){
   int x=r&3,y=r>>2;return x==2||y==2||((x+y)&3)==2;
 }
 void initialize(){
   for(int a=0;a<R;a++)for(int b=0;b<R;b++){
      add[a][b]=plusr(a,b);if(!add[a][b])minus[a]=b;
   }
   for(int a=0;a<R;a++){
      ok[a]=0;for(int b=0;b<R;b++)if(compatible(add[b][minus[a]]))ok[a]|=B(1)<<b;
      assert(__builtin_popcount(ok[a])==9);
      mul[0][a]=0;for(int j=1;j<=7;j++)mul[j][a]=add[mul[j-1][a]][a];
   }
   int counter=0;
   for(int a=0;a<R;a++)for(int b=a+1;b<R;b++)if(ok[a]>>b&1)
    for(int c=b+1;c<R;c++)if((ok[a]&ok[b])>>c&1)
     for(int d=c+1;d<R;d++)if((ok[a]&ok[b]&ok[c])>>d&1){
      int w=(1<<a)|(1<<b)|(1<<c)|(1<<d);
      for(int k=w;;k=(k-1)&w){avail[k]|=w^k;if(!k)break;}
     }
   auto registerAuto=[&](array<int,R> f){
     for(int i=0;i<R;i++){
        if(f[i]==i)stabilizer[i]|=M(1)<<counter;
        if(f[i]<i)smaller[i]|=M(1)<<counter;
        assert(compatible(i)==compatible(f[i]));
        for(int j=0;j<R;j++)assert(add[f[i]][f[j]]==f[add[i][j]]);
     }
     ++counter;
   };
   for(int a=0;a<R;a++)for(int b=0;b<R;b++){
      if(!(((a&1)&(b>>2))^((b&1)&(a>>2))))continue;
      array<int,R> f{};bool ok=true;
      for(int i=0;i<R;i++){
         f[i]=add[mul[i&3][a]][mul[i>>2][b]];
         if(compatible(i)!=compatible(f[i]))ok=false;
      }
      if(ok)registerAuto(f);
   }
   printf("automorphisms %d\n",counter);assert(counter<=64);
   for(int e=1;e<=7;e++)for(int m=0;m<R;m++)for(int j=0;j<256;j++)for(int t=0;t<R/8;t++){
      B q=0;for(int x=0;x<R;x++)if((B(j)<<(8*t))&(B(1)<<add[m][mul[e][x]]))q|=B(1)<<x;
      pre[e][m][t][j]=q;
   }
   for(int n=2;n<=N;n++){
     int i=np-1,x=n,e=0;while(n%P[i])i--;
     if(i>=27)continue;
     while(x%P[i]==0){x/=P[i];++e;}
     block[i].push_back({n,x,e});
   }
 }
 void finish(const State& s){
   printf("SURVIVOR E=%d\n",s.ex);for(int i=0;i<27;i++)printf("%d:(%d,%d) ",P[i],hr[P[i]],hc[P[i]]);puts("");fflush(stdout);exit(0);
 }
 inline B roots(const State& s,int i,int c){
    B valid=ALL,flex=0; M met=0;
    for(const auto &z:block[i]){
       int col=(hc[z.rest]+c*z.e)%53;
       B f=s.f[col];
       if(f==ALL)continue;
       if(!f)return 0;
       if(s.ex<0&&s.n[col]<3){
           if(met&(1ull<<col))continue;
           met|=1ull<<col;
       }
       auto &q=pre[z.e][hr[z.rest]];
       B u=q[0][f&255]|q[1][(f>>8)&255];
       if(s.ex<0&&s.n[col]<3)flex=(flex&u)|valid;else flex&=u;
       valid&=u;if(!(valid|flex))return 0;
    }
    return valid|flex;
 }
 void dfs(int i,const State &s,M autos){
   totals[i]++;
   if(i==27){finish(s);return;}
   int p=P[i],a=0,b=53,lo=0;
   if(!i){a=1;b=2;}
   if(i==1){a=splitlo;b=splithi;}
   if(i>=7 && N/p==N/P[i-1]){a=hc[P[i-1]];lo=hr[P[i-1]];}
   B mask=ALL;
   if(i<6)for(int k=0;k<R;k++)if(smaller[k]&autos)mask&=~(B(1)<<k);
   if(i==0)mask&=B(((M(1)<<last)-1)^((M(1)<<first)-1));
   for(int c=a;c<b;c++){
      if(!s.f[c])continue;
      B v=roots(s,i,c)&mask;
      if(c==a)v&=B(M(ALL)<<lo);
      while(v){
         int r=__builtin_ctz(v);v&=v-1;
         if((++tries&262143)==0&&elapsed()>=seconds){report("LIMIT",hc[3]);exit(2);}
         State t=s;bool keep=true;
         for(auto&z:block[i]){
            int x=(hc[z.rest]+c*z.e)%53,y=add[hr[z.rest]][mul[z.e][r]];
            if(!(t.f[x]&(B(1)<<y))){
                if(t.ex>=0||t.n[x]>=3){keep=false;break;}
                t.ex=x;
            }
            hr[z.n]=y;hc[z.n]=x;t.n[x]++;t.chosen[x]|=1<<y;
            t.f[x]=t.ex==x?(t.n[x]<3?ALL:0):avail[t.chosen[x]];
         }
         if(keep)dfs(i+1,t,autos&stabilizer[r]);
      }
   }
 }
 void run(int argc,char**argv){
   first=atoi(argv[2]);last=atoi(argv[3]);splitlo=atoi(argv[4]);splithi=atoi(argv[5]);seconds=atoi(argv[6]);
   if(first<0||last>R||first>=last||splitlo<0||splithi>53||splitlo>=splithi||seconds<1)abort();
   start=clock();initialize();
   printf("representatives ");for(int r=0;r<R;r++)if(!smaller[r])printf("%d ",r);puts("");fflush(stdout);
   State s{};for(auto &x:s.f)x=ALL;s.f[0]=ok[0];s.n[0]=1;s.chosen[0]=1;
   dfs(0,s,~M(0));report("DONE",splithi);
 }
};
int main(int argc,char**argv){
 if(argc!=7)return 1;
 static Solver<true>s;s.run(argc,argv);
}
