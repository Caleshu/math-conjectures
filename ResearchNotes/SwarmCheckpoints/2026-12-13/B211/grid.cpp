// Rows in an abelian 2-group of order 16, columns in Z_53.
// Independent sets contained in a single column have shape U.
#include <algorithm>
#include <vector>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
using namespace std;
using B=uint16_t;
constexpr int N=211,C=53,K=16,M=C*K;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int np=sizeof(P)/sizeof(P[0]);
int n1,n2,n3,n4,shape[4],startR,endR,secs;
int add[K][K],neg[K],mul[8][K],rr[N+1],cc[N+1],wr[N+1],wc[N+1];
B ok[K],pre[8][K][2][256];
int closed[65536],near[65536];
struct Cell{int n,m,e;};
vector<Cell> block[np];
long long counts[np],nodes;
clock_t start;
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(int j){
 printf("G=%d/%d/%d U=%d,%d,%d r=%d t=%.3f ",n1,n2,n3,shape[1],shape[2],shape[3],j,elapsed());
 for(int i=0;i<np&&counts[i];i++)printf("%d:%lld ",P[i],counts[i]);puts("");fflush(stdout);
}
struct State{B f[C],used[C];int deficit;};
void verify(){
 B f[C];for(auto &z:f)z=65535;
 for(int n=1;n<=N;n++){
   int x=0,y=0,m=n;
   for(int p:P)while(m%p==0){m/=p;x=add[x][wr[p]];y=(y+wc[p])%C;}
   if(m!=1||!(f[y]&(1u<<x)))abort();
   f[y]&=ok[x];
 }
 puts("FOUND");for(int p:P)printf("%d:(%d,%d) ",p,wr[p],wc[p]);puts("");report(wr[2]);exit(0);
}
void finish(const State& s){
    int i=27;
    for(int c=0;c<C;c++){
       int z=s.used[c],m=closed[z]?closed[z]:near[z];if(!m)abort();
       B fill=m&~z;
       while(fill){
          int r=__builtin_ctz(fill);fill&=fill-1;
          if(i<np){wr[P[i]]=r;wc[P[i]]=c;i++;}
       }
    }
    if(i==np)verify();
}
inline int mul53(int r,int q,int c){int a=q*c+r;return a%C;}
void dfs(int i,const State& s){
    ++counts[i];
    if(i==27){finish(s);return;}
    int p=P[i],lo=i==0?1:0,hi=i==0?2:C,first=0;
    if(i&&N/p==N/P[i-1]){lo=wc[P[i-1]];first=wr[P[i-1]]+1;}
    for(int c=lo;c<hi;c++){
       B valid=s.f[c];
       if(c==lo)valid&=B(65535u<<first);
       if(!valid)continue;
       if(i==0)valid&=B((65535u<<startR)&((1u<<endR)-1));
       for(auto &v:block[i]){
          if(v.n==p)continue;
          int d=mul53(cc[v.m],v.e,c);
          B f=s.f[d];if(f==65535)continue;
          auto &lut=pre[v.e][rr[v.m]];
          valid &= (lut[0][f&255]|lut[1][f>>8]);
          if(!valid)break;
       }
       while(valid){
          int r=__builtin_ctz(valid);valid&=valid-1;
          if(i==0)report(r);
          if((++nodes&1048575)==0&&elapsed()>secs){report(wr[2]);exit(2);}
          wr[p]=r;wc[p]=c;State t=s;bool good=true;
          for(auto &v:block[i]){
             int a=add[mul[v.e][r]][rr[v.m]],b=mul53(cc[v.m],v.e,c);
             rr[v.n]=a;cc[v.n]=b;
             B old=t.used[b],nw=old|(1u<<a);
             t.f[b]&=ok[a];t.used[b]=nw;
             if(!closed[nw]){
                 if(!near[nw]||(closed[old]&&++t.deficit>1)){good=false;break;}
             }
          }
          if(good)dfs(i+1,t);
       }
    }
}
void init(){
 int dims[]={n1,n2,n3,n4};
 for(int a=0;a<K;a++)for(int b=0;b<K;b++){
    int x=a,y=b,l=1,z=0;
    for(int d:dims){z+=l*((x+y)%d);x/=d;y/=d;l*=d;}
    add[a][b]=z;if(!z)neg[a]=b;
 }
 for(int a=0;a<K;a++){
    ok[a]=65535;
    for(int r:shape)for(int t:shape)ok[a]&=~(1u<<add[a][add[r][neg[t]]]);
    for(int e=1;e<=7;e++)mul[e][a]=add[a][mul[e-1][a]];
 }
 for(int e=1;e<=7;e++)for(int m=0;m<K;m++)for(int j=0;j<256;j++)for(int l=0;l<2;l++){
   B b=0;
   for(int r=0;r<K;r++)if((j<<(8*l))&(1u<<add[m][mul[e][r]]))b|=1u<<r;
   pre[e][m][l][j]=b;
 }
 for(int mask=0;mask<65536;mask++){
   int k=__builtin_popcount(mask);if(k!=4&&k!=3)continue;
   bool valid=true;
   for(int i=0;i<16;i++)if(mask&(1u<<i))if(mask&~(ok[i]|(1u<<i)))valid=false;
   if(!valid)continue;
   for(int j=mask;;j=(j-1)&mask){(k==4?closed[j]:near[j])=mask;if(!j)break;}
 }
 for(int n=2;n<=N;n++){
   int i=np-1,m=n,e=0;while(n%P[i])i--;
   while(m%P[i]==0){m/=P[i];e++;}
   block[i].push_back({n,m,e});
 }
}
int main(int argc,char**argv){
 if(argc!=10){puts("grid n1 n2 n3 u1 u2 u3 first last_exclusive cpu_seconds");return 1;}
 n1=atoi(argv[1]);n2=atoi(argv[2]);n3=atoi(argv[3]);n4=16/n1/n2/n3;
 for(int i=1;i<4;i++)shape[i]=atoi(argv[i+3]);
 startR=atoi(argv[7]);endR=atoi(argv[8]);secs=atoi(argv[9]);
 start=clock();init();
 State s{};for(B &z:s.f)z=65535;s.f[0]=ok[0];s.used[0]=1;
 if(!closed[0])return 1;
 dfs(0,s);report(endR);
}
