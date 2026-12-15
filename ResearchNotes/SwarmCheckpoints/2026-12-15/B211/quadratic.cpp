// Finite checks for polynomial colorings of degree at most two.
// Rows in C4*C4*C2 or C8*C2, columns in F_53. All arithmetic integral.
// Compile with clang++ -O3 -std=c++17 quadratic.cpp -o quadratic.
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
struct State{B f[C];};
template<bool binary> struct Solver{
 static constexpr int R=binary?32:16;
 static constexpr B ALL=B((M(1)<<R)-1);
 B ok[R],pre[8][R][R/8][256],less[R][1];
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
   if constexpr(binary)return ((a+b)&3)|(((a&12)+(b&12))&12)|((a^b)&16);
   return ((a+b)&7)|((a^b)&8);
 }
 static int palette(int a){
   if constexpr(binary){int z=a>>4;return ((((a&3)-z)&2)>>1)|(((a>>2)-z)&2);}
   return (((a+2*(a>>3))&2)>>1)|((a&4)>>1);
 }
 bool compatible(int r){
   if constexpr(binary){
      for(int a=0;a<R;a++)if(palette(a)==palette(add[r][a]))return false;
      return true;
   }
   // The two numerators of orders 8 and 4 are both even on
   // same-column differences and share their low bit everywhere.
   return !(r&1)&&((r&7)==4||((r+2*(r>>3))&3)==2);
 }
 void initialize(){
   for(int a=0;a<R;a++)for(int b=0;b<R;b++){
      add[a][b]=plusr(a,b);if(!add[a][b])minus[a]=b;
   }
   for(int a=0;a<R;a++){
      ok[a]=0;for(int b=0;b<R;b++)if(compatible(add[b][minus[a]]))ok[a]|=B(1)<<b;
      assert(__builtin_popcount(ok[a])==(binary?9:5));
      mul[0][a]=0;for(int j=1;j<=7;j++)mul[j][a]=add[mul[j-1][a]][a];
   }
   int counter=0;
   auto registerAuto=[&](array<int,R> f){
     for(int i=0;i<R;i++){
        if(f[i]==i)stabilizer[i]|=M(1)<<counter;
        if(f[i]<i)smaller[i]|=M(1)<<counter;
        assert(compatible(i)==compatible(f[i]));
        for(int j=0;j<R;j++)assert(add[f[i]][f[j]]==f[add[i][j]]);
     }
     ++counter;
   };
   if constexpr(binary){
      int t[]={1,4,21};
      do{
        for(int s=0;s<8;s++){
           int v[3];for(int i=0;i<3;i++)v[i]=(s>>i)&1?minus[t[i]]:t[i];
           array<int,R> f{};
           for(int i=0;i<R;i++){
              int z=i>>4,x=((i&3)-z)&3,y=(((i>>2)&3)-z)&3;
              f[i]=add[add[mul[x][v[0]]][mul[y][v[1]]]][z?v[2]:0];
           }
           registerAuto(f);
        }
      }while(next_permutation(t,t+3));
   }else{
      for(int a:{1,3,5,7,9,11,13,15})for(int b:{8,12}){
         array<int,R> f{};for(int x=0;x<16;x++)f[x]=add[mul[x&7][a]][(x&8)?b:0];
         registerAuto(f);
      }
   }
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
 void witness(){
   int c0[N+1]{},r0[N+1]{};
   for(int n=1;n<=N;n++){
      int x=n;for(int p:P)while(x%p==0){c0[n]=(c0[n]+hc[p])%53;r0[n]=add[r0[n]][hr[p]];x/=p;}
   }
   for(int base=0;base<R;base++){
      bool used[212]{};
      for(int n=1;n<=N;n++){
        int y=53*palette(add[base][r0[n]])+c0[n];if(used[y])abort();used[y]=true;
      }
   }
   puts("WITNESS");for(int p:P)printf("%d:(%d,%d) ",p,hr[p],hc[p]);puts("");fflush(stdout);exit(0);
 }
 void finish(const State& s){
   int i=27;
   for(int c=0;c<C;c++){
      B f=s.f[c];while(f&&i<np){int x=__builtin_ctz(f);hc[P[i]]=c;hr[P[i]]=x;++i;f&=ok[x];}
   }
   if(i==np)witness();
 }
 inline B roots(const State& s,int i,int c){
    B valid=s.f[c];
    for(const auto &z:block[i]){
       if(z.n==P[i])continue;
       B f=s.f[(hc[z.rest]+c*z.e)%53];
       if(f==ALL)continue;
       if(!f)return 0;
       auto &q=pre[z.e][hr[z.rest]];
       B u=q[0][f&255]|q[1][(f>>8)&255];
       if constexpr(binary)u|=q[2][(f>>16)&255]|q[3][f>>24];
       valid&=u;if(!valid)return 0;
    }
    return valid;
 }
 void dfs(int i,const State &s,M autos){
   totals[i]++;
   if(i==27){finish(s);return;}
   int p=P[i],a=0,b=53,lo=0;
   if(!i){a=1;b=2;}
   if(i==1){a=splitlo;b=splithi;}
   if(i>=7 && N/p==N/P[i-1]){a=hc[P[i-1]];lo=hr[P[i-1]]+1;}
   B mask=ALL;
   if(i<6&&autos!=1)for(int k=0;k<R;k++)if(smaller[k]&autos)mask&=~(B(1)<<k);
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
            if(!(t.f[x]&(B(1)<<y))){keep=false;break;}
            hr[z.n]=y;hc[z.n]=x;t.f[x]&=ok[y];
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
   State s;for(B &x:s.f)x=ALL;s.f[0]=ok[0];
   dfs(0,s,~M(0));report("DONE",splithi);
 }
};
int main(int argc,char**argv){
 if(argc!=7)return 1;
 if(argv[1][0]=='V'){static Solver<true> s;s.run(argc,argv);}
 else{static Solver<false>s;s.run(argc,argv);}
}
