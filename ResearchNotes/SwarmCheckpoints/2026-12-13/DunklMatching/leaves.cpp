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
// Evaluate all leaf multiplicity choices 0,1,2 in each variable.
void evaluate(u64 g){
  int W=1<<n;
  for(int S=0;S<W;S++){
    int s=pcs[S],m=n-s;
    auto &v=values[subindex[S]];
    v=Hvec{};v.v[s]=1;
    if(m<=1)continue;
    u64 e=g&edgemask[S],newg=0;int ids[MAX];int cnt=0;
    for(int b=(W-1)^S;b;b&=b-1)ids[cnt++]=__builtin_ctz(b);
    assert(cnt==m);
    for(int j=1;j<m;j++)for(int i=0;i<j;i++)
      newg|= ((e>>duo[ids[i]][ids[j]])&1ULL)<<duo[i][j];
    Cache h=getH(m,newg);
    v.v[s+1]=h.h1;
    if(m>=4)v.v[s+2]=h.h2;
    if(m>=6)v.v[s+3]=h.h3;
    if(m>=8)v.v[s+4]=h.h4;
  }
  assert(values[0].v[1]==n-1);
  for(int j=0;j<n;j++){
    int d=p3[j];
    for(int u=0;u<(1<<(n-j-1));u++){
      int pos=subindex[u<<(j+1)];
      for(int i=pos;i<pos+d;i++){
        auto &A=values[i];auto &B=values[i+d];auto &C=values[i+2*d];
        for(int k=0;k<=n;k++){int z=A.v[k]+B.v[k];C.v[k]=z+B.v[k];B.v[k]=z;}
      }
    }
  }
}
void verifyLeaves(const char *line){
  int len=p3[n];
  for(int k=3;k<n;k++){
    for(int i=0;i<len;i++){
      auto &w=values[i].v;
      ll x=1LL*k*w[k]*w[k], y=1LL*(k+1)*w[k-1]*w[k+1];
      ab[i]={x-y,y};
    }
    // For each quadratic coordinate, (p(0),p(1),p(2)) to the three
    // forward differences at zero. The second difference is scaled by 2!.
    for(int z=0;z<n;z++){
      int d=p3[z];
      for(int b=0;b<len;b+=3*d)for(int i=b;i<b+d;i++){
        auto &a=ab[i],&v=ab[i+d],&w=ab[i+2*d];
        w.a=w.a-2*v.a+a.a;w.b=w.b-2*v.b+a.b;
        v.a-=a.a;v.b-=a.b;
      }
    }
    // Product by sum x_i takes binomial-basis differences F_beta to
    // |beta| F_beta+sum beta_i F_{beta-e_i}. Deltas use (r-k)(U-V)-V.
    for(int i=0;i<len;i++)ab[i].b=(n-1+weight[i]-k)*ab[i].a-ab[i].b;
    for(int z=0;z<n;z++){
      int d=p3[z];
      for(int b=0;b<len;b+=3*d)for(int i=b;i<b+d;i++){
        ab[i+d].b+=ab[i].a;ab[i+2*d].b+=2*ab[i+d].a;
      }
    }
    for(int i=0;i<len;i++){
      if(ab[i].b<0||(pairs[i]&&ab[i].a<0)){
        neg++;
        if(neg<=15){
          printf("UNCERTIFIED %s k=%d alpha(base3)=%d coeff=%lld diff=%lld pair=%d\n",line,k,i,ab[i].b,ab[i].a,pairs[i]);
          fflush(stdout);
        }
      }
    }
    checked+=len+1LL*n*len/3;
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
    evaluate(g);verifyLeaves(line);
    rown++;if(rown%4==0)pace();
    if(rown%10000==0){printf("%s n=%d cores=%lld checked=%lld neg=%lld cpu=%.3f wall=%.3f\n",line,n,rown,checked,neg,cpu(),wall());fflush(stdout);}
  }
  printf("FINISHED n=%d cores=%lld checked=%lld neg=%lld misses=%lld hits=%lld exact=%lld,%lld,%lld cpu=%.3f wall=%.3f\n",n,rown,checked,neg,misses,hits,totalq[2],totalq[3],totalq[4],cpu(),wall());
  return neg?3:0;
}
