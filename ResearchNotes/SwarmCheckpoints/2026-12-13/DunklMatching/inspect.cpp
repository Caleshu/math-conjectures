// Coefficient certificate in the falling-factorial basis for arbitrary
// pendant multiplicities on a connected graph. Reads a fixed order 4..9.
// Build alongside certified.cpp, whose exact() uses rational rank.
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
static ll fail[6]={},checks[6]={};
void check(int j,int a,int b,const char *line,int v,int k){
 checks[j]++;
 if(a<b&&fail[j]++<4)printf("bad type %d %s v=%d k=%d %d<%d\n",j,line,v,k,a,b);
}
void audit(u64 g,const char *line){
 Poly a=HH(n,g);assert(a[1]==n-1);
 for(int v=0;v<n;v++){
   int m=n-1; u64 e=0;
   for(int i=0;i<m;i++)for(int j=0;j<i;j++){
     int x=i+(i>=v),y=j+(j>=v);
     e|=((g>>duo[x][y])&1ULL)<<duo[i][j];
   }
   Poly b=HH(m,e);
   for(int k=1;k<=4;k++){
     check(0,a[k]*b[k-1],b[k]*a[k-1],line,v,k);
     check(1,a[k]*b[k],a[k+1]*b[k-1],line,v,k);
     check(2,(a[k]-b[k])*b[k],(a[k+1]-b[k+1])*b[k-1],line,v,k);
     check(3,n*b[k-1]*a[k],(n-k-1)*a[k-1]*b[k],line,v,k);
     if(k>1)check(4,(a[k]-b[k])*b[k-1],(a[k-1]-b[k-1])*b[k],line,v,k);
   }
 }
}
int main(int argc,char **argv){
  frac=argc>=2?max(.01,min(.25,atof(argv[1]))):.05;
  char line[128];
  while(fgets(line,sizeof(line),stdin)){
    line[strcspn(line,"\r\n")]=0;
    if(!line[0])continue;
    if(!n){assert(4<=line[0]-63&&line[0]-63<=9);setup(line[0]-63);}
    assert(n==line[0]-63);
    u64 g=0;for(int j=0;j<n*(n-1)/2;j++)if((line[j/6+1]-63)>>(5-j%6)&1)g|=1ULL<<j;
    audit(g,line);
    rown++;if(rown%4==0)pace();
    if(rown%10000==0){printf("%s n=%d cores=%lld checked=%lld neg=%lld cpu=%.3f wall=%.3f\n",line,n,rown,checked,neg,cpu(),wall());fflush(stdout);}
  }
  printf("FINISHED n=%d cores=%lld checked=%lld neg=%lld misses=%lld hits=%lld exact=%lld,%lld,%lld cpu=%.3f wall=%.3f\n",n,rown,checked,neg,misses,hits,totalq[2],totalq[3],totalq[4],cpu(),wall());
  for(int i=0;i<5;i++)printf("%d checks=%lld fails=%lld\n",i,checks[i],fail[i]);return 0;
}
