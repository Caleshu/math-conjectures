// Checks the two-variable inequalities sufficient for joining by bridges.
// Input is connected graph6 of a fixed order in [2,9].
#define main certified_main
#include "certified.cpp"
#undef main
#include <limits>
#include <climits>
#include <cinttypes>
#include <cstdlib>
#include <array>
#include <utility>

using ll=long long;
constexpr int MAX=9, T=19683, BASE=1<<MAX;
constexpr int KEYLEN=1<<19;
int p3[MAX+1],subindex[BASE],weight[T],pairs[T];
u64 edgemask[BASE];
struct Hvec {int v[MAX+1];};
struct PairY {ll a,b;};
struct Cache {u64 key; unsigned char h1,h2,h3,h4;} memo[KEYLEN];
ll hits=0,misses=0,neg=0,checked=0,verified=0,rown=0,rangechecked=0;
ll ways[10]={},totalq[10]={};
static Hvec values[T];
static PairY ab[T];
int duo[MAX][MAX];
int pcs[BASE];
static void setup(int m){
  init(m);prepare();
  p3[0]=1;for(int i=1;i<=n;i++)p3[i]=3*p3[i-1];
  for(int i=0;i<p3[n];i++){
    int w=0,d=0;for(int j=i;j>0;j/=3){w+=j%3;d+=j%3==2;}
    weight[i]=w;pairs[i]=d;
  }
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)duo[i][j]=duo[j][i]=j*(j-1)/2+i;
  for(int s=0;s<(1<<n);s++){
    pcs[s]=__builtin_popcount(s);
    for(int x=s;x;x&=x-1)subindex[s]+=p3[__builtin_ctz(x)];
    for(int j=1;j<n;j++)for(int i=0;i<j;i++)if(!((s>>i|s>>j)&1))
      edgemask[s]|=1ULL<<duo[i][j];
  }
}
static int inducedRank2full(int m,u64 g,int k){
  int count=0;
  for(int j=0;j<masks[k].words;j++)allowed[k][j]=0;
  for(int j=0;j<(int)cols[k].size();j++){
    u64 need=cols[k][j].need;
    if((need&g)==need){
      allowed[k][j>>6]|=1ULL<<(j&63);count++;
    }
  }
  int C=1;for(int l=1;l<=k;l++)C=C*(m+1-l)/l;
  int ub=min(count,C-C*k/(m-k+1));
  if(!ub)return 0;
  int lb=getmod<false>(k,ub);
  if(lb==ub)return lb;
  totalq[k]++;return exact(k);
}
static Cache getH(int m,u64 g){
  u64 tag=g|(1ULL<<44);int idx=(tag*11400714819323198485ULL)>>(64-19);
  auto&v=memo[idx];if(v.key==tag){hits++;return v;}
  misses++;int p[MAX];iota(p,p+m,0);int r=0;
  for(int j=1;j<m;j++)for(int i=0;i<j;i++)if(g>>duo[i][j]&1){
    int a=p[i],b=p[j];if(a!=b){r++;for(int x=0;x<m;x++)if(p[x]==b)p[x]=a;}
  }
  v={tag,(unsigned char)r,0,0,0};
  if(m>=4)v.h2=inducedRank2full(m,g,2);
  if(m>=6&&v.h2)v.h3=inducedRank2full(m,g,3);
  if(m>=8&&v.h3)v.h4=inducedRank2full(m,g,4);
  return v;
}

using Poly=array<int,7>;
Poly HH(int m,u64 e){
    Cache h=getH(m,e);
    return Poly{1,h.h1,h.h2,h.h3,h.h4,0,0};
}

static long long determinants=0,graphcount=0,roots=0,nonzero=0;
static Poly vecs[512];
static int degree[512];
static int a[13][13];
static void coefficient(int X,int T,int P,int m,const char *line){
 // T=P union Q.  X is the single vertex forbidden on the second side.
 // vecs[S] denotes H_{G-S}.
 for(int i=0;i<=m+1;i++)for(int j=0;j<=m+1;j++)a[i][j]=0;
 int p=pcs[P];
 for(int I=T;;I=(I-1)&T){
   int J=(T^I)|X;
   int left=pcs[I&P],right=p-left;
   for(int u=0;u<=degree[I];u++){
     int value=vecs[I][u];auto *row=a[u+left]+right;
     for(int j=0;j<=degree[J];j++)row[j]+=value*vecs[J][j];
   }
   if(I==0)break;
 }
 determinants++;
 for(int i=0;i<=m;i++)for(int j=0;j<=i&&j+i<=m;j++){
   int x=a[i][j],y=a[j][i],z=j?a[i+1][j-1]:0;
   if(x||y||z)nonzero++;
   if(x<y||y<z){
     printf("FAIL %s n=%d X=%d P=%d Q=%d i=%d j=%d values=%d,%d,%d\n",line,m,X,P,T^P,i,j,x,y,z);
     fflush(stdout);exit(22);
   }
 }
}
static void verify(u64 g,const char *line){
 int V=(1<<n)-1;
 for(int S=0;S<=V;S++){
   int m=n-pcs[S];u64 e=0;int ids[9],z=0;
   for(int w=V^S;w;w&=w-1)ids[z++]=__builtin_ctz(w);
   for(int i=0;i<m;i++)for(int j=0;j<i;j++)
     e|=((g>>duo[ids[i]][ids[j]])&1ULL)<<duo[i][j];
   vecs[S]=HH(m,e);int d=0;while(vecs[S][d+1])d++;degree[S]=d;
 }
 assert(vecs[0][1]==n-1);
 for(int x=1;x<=V;x<<=1){
   roots++;int W=V^x;
   for(int T=W;;T=(T-1)&W){
     for(int P=T;;P=(P-1)&T){
       coefficient(x,T,P,n,line);
       if(!P)break;
     }
     if(!T)break;
   }
 }
}
int main(int argc,char **argv){
 frac=argc>=2?max(.01,min(.20,atof(argv[1]))):.035;
 char line[128];
 while(fgets(line,sizeof(line),stdin)){
   line[strcspn(line,"\r\n")]=0;if(!line[0])continue;
   if(!n){assert(2<=line[0]-63&&line[0]-63<=9);setup(line[0]-63);}
   assert(n==line[0]-63);
   u64 g=0;for(int j=0;j<n*(n-1)/2;j++)if((line[j/6+1]-63)>>(5-j%6)&1)g|=1ULL<<j;
   verify(g,line);graphcount++;pace();
   if(graphcount%500==0){
     printf("n=%d graph=%s graphs=%lld tests=%lld cpu=%.3f wall=%.3f\n",n,line,graphcount,determinants,cpu(),wall());fflush(stdout);
   }
 }
 printf("FINISHED n=%d connected=%lld rooted=%lld polynomials=%lld nonzeroComparisons=%lld cpu=%.3f wall=%.3f\n",n,graphcount,roots,determinants,nonzero,cpu(),wall());
 return 0;
}
