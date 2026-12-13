// D(G) Hilbert ranks. Reads graph6, orders 2..11. Single-threaded, paced.
// All +/-1 columns restrict to the ballot k-subsets because these coordinates
// separate P_k(K_n) in characteristic zero by the triangular matching basis.
// With argument "bounds", use a mod-2 lower bound and the smaller of the number
// of matchings and the dimension for K_n as an upper bound before exact ranks.
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cstring>
#include <cassert>
#include <string>
#include <vector>
#include <algorithm>
#include <numeric>
#include <array>
#include <map>
#include <chrono>
#include <thread>
#include <ctime>
#include <gmpxx.h>
using namespace std;
using u64=uint64_t;
using u128=__uint128_t;
constexpr int N=11, D=180, K=5;
static double frac=0.17;
static double cpu(){return clock()/(double)CLOCKS_PER_SEC;}
static auto start=chrono::steady_clock::now();
static double wall(){return chrono::duration<double>(chrono::steady_clock::now()-start).count();}
static void pace(){
  static double prev=0,prevw=0; double now=cpu();
  if(now<prev+.010)return;
  double dt=(now-prev)/frac-(wall()-prevw);
  if(dt>0) this_thread::sleep_for(chrono::duration<double>(dt));
  prev=cpu(); prevw=wall();
}
inline int ctz(u128 a){return ((u64)a)?__builtin_ctzll((u64)a):64+__builtin_ctzll((u64)(a>>64));}
struct Col {
  u64 need; u128 mod2;
  int8_t vals[1<<K]; uint8_t idx[1<<K]; int nz;
};
int n,dim[K+1],idx[1<<N],h[K+1],nu;
vector<Col> cols[K+1];
vector<const Col*> sel[K+1];
void fillcols(int freev,int k, int *pos, int *sg, u64 need){
  if(k>=2){
    Col v={};v.need=need;
    for(int j=0;j<(1<<k);j++)if(idx[pos[j]]>=0){
      int i=idx[pos[j]];
      v.idx[v.nz]=i;v.vals[v.nz++]=sg[j];
      if(i<128)v.mod2|=(u128)1<<i;
    }
    assert(v.nz>0);cols[k].push_back(v);
  }
  for(int cand=freev;cand;cand&=cand-1){
    int a=cand&-cand,ai=__builtin_ctz(a);
    for(int others=cand-a;others;others&=others-1){
      int b=others&-others,bi=__builtin_ctz(b);
      int next[1<<K],ns[1<<K],l=1<<k;
      for(int j=0;j<l;j++){
        next[j]=pos[j]|b;ns[j]=sg[j];next[j+l]=pos[j]|a;ns[j+l]=-sg[j];
      }
      fillcols(cand-a-b,k+1,next,ns,need|(u64(1)<<(bi*(bi-1)/2+ai)));
    }
  }
}
void init(int order){
  n=order;assert(n>=2&&n<=N);
  for(int k=0;k<=K;k++) {cols[k].clear();sel[k].clear();dim[k]=0;}
  for(int v=(1<<n)-1;v>=0;v--){
    int d=0;bool ok=true;
    for(int j=0;j<n;j++)if((d+=(v>>j&1)?-1:1)<0){ok=false;break;}
    idx[v]=ok?dim[__builtin_popcount(v)]++:-1;
  }
  for(int k=0;k<=K;k++)assert(dim[k]<=D);
  int p=0,s=1;fillcols((1<<n)-1,0,&p,&s,0);
  for(int k=2;k<=K;k++){
    stable_sort(cols[k].begin(),cols[k].end(),[](const Col& a,const Col& b){return a.nz<b.nz;});
    sel[k].reserve(cols[k].size());
  }
}
int mod2rank(int k,int target){
  assert(dim[k]<=128);
  u128 piv[128]={};int rk=0;
  for(auto c:sel[k]){
    u128 t=c->mod2;while(t){
      int i=ctz(t);
      if(!piv[i]){piv[i]=t;if(++rk>=target)return rk;break;}
      t^=piv[i];
    }
  }
  return rk;
}
long long int nrank=0,ngmp=0,automatic=0,graphs=0,lowbound=0,nonsat=0;
int rankbig(int k){
  ++ngmp;
  int d=dim[k],rk=0;
  vector<vector<mpq_class>> piv(d);
  for(auto c:sel[k]){
    vector<mpq_class> v(d);
    for(int j=0;j<c->nz;j++)v[c->idx[j]]=c->vals[j];
    for(int i=0;i<d;i++)if(v[i]!=0){
      auto &p=piv[i];
      if(p.empty()){
        for(int j=i+1;j<d;j++)v[j]/=v[i];
        v[i]=1;p=move(v);if(++rk==d)return rk;break;
      }
      for(int j=i+1;j<d;j++)v[j]-=v[i]*p[j];
    }
  }
  return rk;
}
using Z=long long int;
constexpr Z lim=1000000000;
struct Vec {
  Z a[D]; int lo,hi;
};
static Vec ps[D];
int rankQ(int k){
  ++nrank;
  int d=dim[k],rk=0;
  bool pivot[D]={};
  for(const Col *c:sel[k]){
    Vec v; memset(v.a,0,d*sizeof(Z));int lo=d,hi=0;
    for(int j=0;j<c->nz;j++){
      int x=c->idx[j];v.a[x]=c->vals[j];lo=min(lo,x);hi=max(hi,x);
    }
    for(int i=lo;i<=hi;i++)if(v.a[i]){
      Vec& p=ps[i];
      if(!pivot[i]){
        pivot[i]=true;p.hi=hi;memcpy(p.a+i,v.a+i,(hi-i+1)*sizeof(Z));if(++rk==d)return rk;break;
      }
      Z b=v.a[i],a=p.a[i];
      if(a<0){a=-a;b=-b;}
      if(a>1){Z g=gcd(a,b);a/=g;b/=g;}
      hi=max(hi,p.hi);
      if(a==1&&b==1){
        for(int j=i+1;j<=p.hi;j++)v.a[j]-=p.a[j];
      }else if(a==1&&b==-1){
        for(int j=i+1;j<=p.hi;j++)v.a[j]+=p.a[j];
      }else{
        for(int j=i+1;j<=p.hi;j++)v.a[j]=a*v.a[j]-b*p.a[j];
        if(a!=1)for(int j=p.hi+1;j<=hi;j++)v.a[j]*=a;
      }
      Z mx=0;for(int j=i+1;j<=hi;j++)mx=max(mx,abs(v.a[j]));
      if(mx>lim){
        Z g=0;for(int j=i+1;j<=hi;j++)g=gcd(g,v.a[j]);
        if(mx/g>lim)return rankbig(k);
        for(int j=i+1;j<=hi;j++)v.a[j]/=g;
      }
    }
  }
  return rk;
}

// Bitset intersection tells which complete-graph matchings are in the input.
// Precomputed block of six graph6 edge flags at a time.
constexpr int ROWS=11, WDS=280;
struct Bits {u64 a,b,c;};
Bits bm3[N+1][17500];
struct Table {u64 m[10][64][WDS];int words;};
Table masks[K+1];
static u64 allowed[K+1][WDS];
int g6chunk(int x){int r=0; for(int i=0;i<6;i++){r=2*r+(x&1);x>>=1;}return r;}
void prepare(){
  int nq=(n*(n-1)/2+5)/6;
  for(int k=2;k<=n/2;k++){
    auto &t=masks[k];
    t.words=(cols[k].size()+63)/64;assert(t.words<=WDS);
    for(int idx=0;idx<(int)cols[k].size();idx++){
      auto &c=cols[k][idx];
      auto &v=bm3[k][idx];v={0,0,0};
      for(int l=0;l<c.nz;l++){
        int i=c.idx[l];
        if(i<64)v.a|=1ULL<<i;else if(i<128)v.b|=1ULL<<(i-64);else v.c|=1ULL<<(i-128);
      }
      for(int j=0;j<nq;j++){
        int need=g6chunk(c.need>>(j*6)&63);
        for(int x=0;x<64;x++)if((x&need)==need)t.m[j][x][idx/64]|=1ULL<<(idx%64);
      }
    }
  }
}
int selectMatchings(int k,const char *s){
  int nq=(n*(n-1)/2+5)/6, count=0;auto &t=masks[k];auto *a=allowed[k];
  const u64 *b[10];for(int j=0;j<nq;j++)b[j]=t.m[j][s[1+j]-63];
  if(nq==8)for(int i=0;i<t.words;i++)a[i]=b[0][i]&b[1][i]&b[2][i]&b[3][i]&b[4][i]&b[5][i]&b[6][i]&b[7][i];
  else if(nq==10)for(int i=0;i<t.words;i++)a[i]=b[0][i]&b[1][i]&b[2][i]&b[3][i]&b[4][i]&b[5][i]&b[6][i]&b[7][i]&b[8][i]&b[9][i];
  else for(int i=0;i<t.words;i++){a[i]=~0ULL;for(int j=0;j<nq;j++)a[i]&=b[j][i];}
  for(int i=0;i<t.words;i++)count+=__builtin_popcountll(a[i]);
  return count;
}
template<bool three> int getmod(int k,int target){
  Bits piv[192]={};int rank=0;
  for(int j=0;j<masks[k].words;j++)for(u64 x=allowed[k][j];x;x&=x-1){
    Bits v=bm3[k][64*j+__builtin_ctzll(x)];
    while(v.a){
      auto &p=piv[__builtin_ctzll(v.a)];if(!p.a){p=v;goto newpivot;}
      v.a^=p.a;v.b^=p.b;if(three)v.c^=p.c;
    }
    while(v.b){
      auto &p=piv[64+__builtin_ctzll(v.b)];if(!p.b){p=v;goto newpivot;}
      v.b^=p.b;if(three)v.c^=p.c;
    }
    if(three)while(v.c){
      auto &p=piv[128+__builtin_ctzll(v.c)];if(!p.c){p=v;goto newpivot;}
      v.c^=p.c;
    }
    continue;
    newpivot: if(++rank==target)return rank;
  }
  return rank;
}
int exact(int k){
  sel[k].clear();
  for(int j=0;j<masks[k].words;j++)for(u64 x=allowed[k][j];x;x&=x-1)sel[k].push_back(&cols[k][64*j+__builtin_ctzll(x)]);
  return rankQ(k);
}
long long skipped=0,seen=0,shadowCount=0,full=0,tests[K]={},stricties=0;
void report(){
  printf("seen=%lld skipped=%lld tested=%lld fully_modular=%lld used_shadow=%lld complete_vectors=%lld exact_rank_calls=%lld GMP=%lld cpu=%.3f wall=%.3f\n",seen,skipped,graphs,automatic,shadowCount,full,nrank,ngmp,cpu(),wall());
  printf("tested at k=1..4: %lld %lld %lld %lld\n",tests[1],tests[2],tests[3],tests[4]);fflush(stdout);
}
int main(int argc,char**argv){
  long long offset=argc>=2?atoll(argv[1]):0;
  if(argc>2)frac=max(.01,min(.25,atof(argv[2])));
  bool useShadow=!(argc>3&&atoi(argv[3])==0);
  long long delta=argc>4?atoll(argv[4]):250000;assert(delta>0);
  char line[260];
  while(fgets(line,sizeof(line),stdin)){
    line[strcspn(line,"\r\n")]=0;
    if(!line[0])continue;
    ++seen;
    if(seen<=offset){++skipped;continue;}
    if(n!=line[0]-63){assert(!n);init(line[0]-63);prepare();}
    int parts[N];iota(parts,parts+n,0);int r=0;
    for(int j=1,l=0;j<n;j++)for(int i=0;i<j;i++,l++)if(((line[1+l/6]-63)>>(5-l%6))&1){
      int a=parts[i],b=parts[j];if(a!=b){r++;for(int x=0;x<n;x++)if(parts[x]==a)parts[x]=b;}
    }
    h[0]=1;h[1]=r;nu=(r>0);
    int ub[K+1]={1,r},lb[K+1]={1,r};
    for(int k=2;k<=n/2;k++){
      int count=selectMatchings(k,line);
      if(!count)break;
      ub[k]=min(dim[k],count);nu=k;
    }
    for(int k=1;k<nu;k++)tests[k]++;
    long long old=nrank;bool usedShadow=false;
    // k=1 is automatic by the r square-zero generators. For other indices
    // use exact bounds only. h[k+1]/D[k+1]<=h[k]/D[k] is the shadow lemma.
    auto result=[&](int k,bool trial=false)->bool{
      if(1LL*k*(r-k)*lb[k]*lb[k]>=1LL*(k+1)*(r-k+1)*ub[k-1]*ub[k+1])return true;
      if(useShadow&&1LL*k*(r-k)*lb[k]*dim[k]>=1LL*(k+1)*(r-k+1)*ub[k-1]*dim[k+1]){
        if(!trial)usedShadow=true;return true;
      }
      return false;
    };
    auto setexact=[&](int k){
      if(lb[k]!=ub[k])lb[k]=ub[k]=exact(k);
    };
    for(int k=2;k<nu;k++){
      if(result(k))continue;
      int target=lb[k];
      int high=ub[k]+1;
      while(target+1<high){int x=(target+high)/2;lb[k]=x;if(result(k,true))high=x;else target=x;}
      target=high;
      target=min(target,ub[k]);lb[k]=dim[k]<=128?getmod<false>(k,target):getmod<true>(k,target);
      if(result(k))continue;
      // Tighten the smaller preceding rank, then the middle rank, then the next rank.
      setexact(k-1);if(result(k))continue;
      setexact(k);if(result(k))continue;
      setexact(k+1);
      if(!result(k)){
        printf("CANDIDATE n=%d graph=%s k=%d",n,line,k);
        for(int j=0;j<=nu;j++){setexact(j);printf(" %d",lb[j]);}
        printf("\n");fflush(stdout);return 30;
      }
    }
    automatic+=old==nrank;shadowCount+=usedShadow;
    bool all=true;for(int k=2;k<=nu;k++)if(lb[k]!=ub[k])all=false;full+=all;
    graphs++;if(graphs%128==0)pace();
    if(graphs%delta==0){printf("checkpoint %s ",line);report();}
  }
  printf("FINISHED n=%d ",n);report();return 0;
}
