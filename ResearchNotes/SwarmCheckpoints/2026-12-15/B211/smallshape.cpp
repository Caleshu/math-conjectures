// Tests packings in 53 columns with 8 or 12 rows and a fixed two- or three-point shape.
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
const char *names[]={"8/1","8/2","4x2/1","12/1","Vx3"};
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int np=sizeof(P)/sizeof(P[0]);
struct Entry{int n,rest,e;};
struct State{B f[C],normal[C];int exc;};
template<int mode> struct Solver{
 static constexpr int R=mode<=2?8:12, Q=mode<=2?2:3;
 static constexpr B ALL=B((M(1)<<R)-1);
 B ok[R],pure[R],pre[8][R][2][256];
 M stabilizer[R]{},smaller[R]{};
 int add[R][R],mul[8][R],minus[R],hc[N+1]{},hr[N+1]{};
 vector<Entry> block[27];
 unsigned long long totals[28]{},tries=0;
 clock_t start;double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
 int seconds,first,last,splitlo,splithi;
 void report(const char *kind,int i) {
   printf("%s %s r2=%d c3=%d t=%.3f nodes=%llu ",names[mode],kind,hr[2],i,elapsed(),tries);
   for(int j=0;j<=27;j++){if(!totals[j])break;printf("%d:%llu ",P[j],totals[j]);}puts("");fflush(stdout);
 }
 static int plusr(int a,int b){
   if constexpr(mode==2)return ((a+b)&3)|((a^b)&4);
   if constexpr(mode==4)return ((a^b)&3)+4*((a/4+b/4)%3);
   return (a+b)%R;
 }
 static bool compatible(int r){
   if(!r)return false;
   if constexpr(mode==0)return r!=1&&r!=7;
   if constexpr(mode==1)return r!=2&&r!=6;
   if constexpr(mode==2)return r!=1&&r!=3;
   if constexpr(mode==3)return r>=3&&r<=9;
   return (r<4)||(r%4==0);
 }
 static bool uniform(int r){
    if constexpr(mode==0)return !(r&1);
    if constexpr(mode==3)return !(r%3);
    if constexpr(mode==4)return r<4;
    return true;
 }
 void initialize(){
   for(int a=0;a<R;a++)for(int b=0;b<R;b++){
      add[a][b]=plusr(a,b);if(!add[a][b])minus[a]=b;
   }
   for(int a=0;a<R;a++){
      ok[a]=pure[a]=0;
      for(int b=0;b<R;b++){
          int d=add[b][minus[a]];
          if(compatible(d)){ok[a]|=B(1)<<b;if(uniform(d))pure[a]|=B(1)<<b;}
      }
      mul[0][a]=0;for(int j=1;j<=7;j++)mul[j][a]=add[mul[j-1][a]][a];
   }
   // Find automorphisms by images of generators 1,4 (also 2 for V).
   int counter=0;
   auto reg=[&](array<int,R> f){
     B seen=0;
     for(int i=0;i<R;i++){
        if(compatible(i)!=compatible(f[i])||uniform(i)!=uniform(f[i]))return;
        seen|=B(1)<<f[i];
        for(int j=0;j<R;j++)if(add[f[i]][f[j]]!=f[add[i][j]])return;
     }
     if(seen!=ALL)return;
     assert(counter<64);
     for(int i=0;i<R;i++){
        if(f[i]==i)stabilizer[i]|=M(1)<<counter;
        if(f[i]<i)smaller[i]|=M(1)<<counter;
     }
     ++counter;
   };
   for(int u=0;u<R;u++)for(int v=0;v<R;v++)for(int w=0;w<R;w++){
      array<int,R> f{};for(int j=0;j<R;j++)f[j]=add[add[(j&1)?u:0][(j&2)?v:0]][mul[j>>2][w]];
      reg(f);
   }
   assert(counter>0);printf("symmetries %d ",counter);
   for(int e=1;e<=7;e++)for(int m=0;m<R;m++)for(int j=0;j<256;j++)for(int t=0;t<2;t++){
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
   puts("SURVIVOR");for(int i=0;i<27;i++)printf("%d:(%d,%d) ",P[i],hr[P[i]],hc[P[i]]);puts("");fflush(stdout);exit(3);
 }
 inline B roots(const State& s,int i,int c){
    B v=ALL,norm=ALL;M seen=0;
    for(const auto &z:block[i]){
       int a=(hc[z.rest]+c*z.e)%53;
       B f=(s.exc<0||s.exc==a)?s.f[a]:s.normal[a];
       if(f==ALL)continue;
       if(!f)return 0;
       auto &q=pre[z.e][hr[z.rest]];
       v&=q[0][f&255]|q[1][f>>8];
       if(!v)return 0;
       if constexpr(mode!=1&&mode!=2){
          if(s.exc<0&&!(seen&(M(1)<<a))){
             seen|=M(1)<<a;
             f=s.normal[a];B b=q[0][f&255]|q[1][f>>8];
             v&=(b|norm);norm&=b;if(!v)return 0;
          }
       }
    }
    return v;
 }
 void dfs(int i,const State &s,M autos){
   totals[i]++;
   if(i==27){finish(s);return;}
   int p=P[i],a=0,b=53,lo=0;
   if(!i){a=1;b=2;}
   if(i==1){a=splitlo;b=splithi;}
   if(i>=7 && N/p==N/P[i-1]){a=hc[P[i-1]];lo=hr[P[i-1]]+1;}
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
            if(!(t.f[x]&(B(1)<<y))){keep=false;break;}
            if(!(t.normal[x]&(B(1)<<y))){
               if(t.exc>=0&&t.exc!=x){keep=false;break;}
               t.exc=x;
            }
            hr[z.n]=y;hc[z.n]=x;t.f[x]&=ok[y];t.normal[x]&=pure[y];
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
   State s;for(B &x:s.f)x=ALL;for(B &x:s.normal)x=ALL;s.f[0]=ok[0];s.normal[0]=pure[0];s.exc=-1;
   dfs(0,s,~M(0));report("DONE",splithi);
 }
};
int main(int argc,char**argv){
 if(argc!=7)return 1;
 switch(atoi(argv[1])){
  case 0:{static Solver<0>s;s.run(argc,argv);break;}
  case 1:{static Solver<1>s;s.run(argc,argv);break;}
  case 2:{static Solver<2>s;s.run(argc,argv);break;}
  case 3:{static Solver<3>s;s.run(argc,argv);break;}
  case 4:{static Solver<4>s;s.run(argc,argv);break;}
  default:return 1;
 }
}
