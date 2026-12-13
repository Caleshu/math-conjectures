// Connected simple graphs in graph6 format. Exact ULC checks, orders 8..16.
// The first two degrees use Theorem 1. Higher degrees use lower bounds from
// mod 2, combinatorial and dimension upper bounds, then exact rational ranks.
// Arguments: fraction of one core, full-rank audit interval (0 disables),
// progress interval, optionally output one full rational vector per input.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <numeric>
#include <thread>
#include <type_traits>
#include <utility>
#include <vector>
#include <gmpxx.h>
using namespace std;
using ll=long long;
using u64=uint64_t;
static auto startTime=chrono::steady_clock::now();
static double cpu(){return clock()/double(CLOCKS_PER_SEC);}
static double wall(){return chrono::duration<double>(chrono::steady_clock::now()-startTime).count();}
static double fraction=.03;
static void pace(){
  static double previous=0,last=0;
  double now=cpu();if(now-previous<.006)return;
  double wait=(now-previous)/fraction-(wall()-last);
  if(wait>0)this_thread::sleep_for(chrono::duration<double>(wait));
  previous=cpu();last=wall();
}
constexpr int N=16,K=N/2,DMAX=3640,WORDS=(DMAX+63)/64;
static inline int pc(int x){return __builtin_popcount(x);}
static inline int low(int x){return __builtin_ctz(x);}
static int n,all,adj[N],row[1<<N];
static int C[N+1][N+1],D[N+1][N+1];
static unsigned stamp[1<<N],epoch;
using A=array<int,K+1>;
static A table[1<<N];
static ll processed,fast,bounded,qneeded,bigCalls,audited,parityCalls,qCalls,columns;
static ll tests[K+1],flows[K+1];
void init(){
  for(int i=0;i<=N;i++){
    C[i][0]=D[i][0]=1;
    for(int j=1;j<=i;j++){
      C[i][j]=C[i-1][j]+C[i-1][j-1];
      D[i][j]=max(0,C[i][j]-C[i][j-1]);assert(D[i][j]<=DMAX);
    }
  }
}
void decode(const char *line){
  int m=line[0]-63;assert(m>=8&&m<=N);
  if(n!=m){
    n=m;all=(1<<n)-1;int cnt[K+1]={};
    for(int s=all;s>=0;s--){
      bool ok=true;int d=0;
      for(int i=0;i<n;i++)if((d+=(s>>i&1)?-1:1)<0){ok=false;break;}
      row[s]=ok?cnt[pc(s)]++:-1;
    }
    for(int i=0;i<=n/2;i++)assert(cnt[i]==D[n][i]);
  }
  assert(strlen(line)==1+(n*(n-1)/2+5)/6);
  fill(adj,adj+n,0);
  for(int j=1,p=0;j<n;j++)for(int i=0;i<j;i++,p++)if((line[1+p/6]-63)>>(5-p%6)&1){
    adj[i]|=1<<j;adj[j]|=1<<i;
  }
  int todo=1,seen=1;
  while(todo){int x=adj[low(todo)]&~seen;todo=(todo&(todo-1))|x;seen|=x;}
  assert(seen==all);
  if(++epoch==0){memset(stamp,0,sizeof(stamp));epoch=1;}
}
// Partition the matchings by the edge at a minimum-degree vertex, if any.
// This gives an upper bound at every node even when the sum is not direct.
const A& upper(int S){
  A& out=table[S];if(stamp[S]==epoch)return out;stamp[S]=epoch;
  int m=pc(S);out={};out[0]=1;if(m<2)return out;
  int u=0,mind=m;
  for(int s=S;s;s&=s-1){
    int j=low(s);int d=pc(adj[j]&S);
    if(d<mind){mind=d;u=j;if(!d)break;}
  }
  int T=S^(1<<u);out=upper(T);
  for(int a=S&adj[u];a;a&=a-1){
    const A &b=upper(T^(a&-a));
    for(int k=1;k<=m/2;k++)out[k]+=b[k-1];
  }
  for(int k=1;k<=m/2;k++){
    int cap=D[m][k]-(mind<k?D[m-mind-1][k-mind-1]:0);
    out[k]=min(out[k],cap);
  }
  return out;
}
struct Parity{
  u64 piv[DMAX][WORDS];
  int used[DMAX],rank=0,width=0,stop=0;
  void reset(int k,int cap){
    for(int i=0;i<rank;i++)memset(piv[used[i]],0,width*sizeof(u64));
    rank=0;width=(D[n][k]+63)/64;stop=cap;
  }
  inline bool add(const int *p,int len){
    u64 v[WORDS];memset(v,0,width*sizeof(u64));columns++;
    for(int i=0;i<len;i++){int z=row[abs(p[i])-1];if(z>=0)v[z>>6]|=1ULL<<(z&63);}
    for(int j=0;j<width;j++)while(v[j]){
      int r=j*64+__builtin_ctzll(v[j]);auto *u=piv[r];
      if(!u[j]){
        used[rank++]=r;memcpy(u+j,v+j,(width-j)*sizeof(u64));return rank==stop;
      }
      for(int t=j;t<width;t++)v[t]^=u[t];
    }
    return false;
  }
};
struct Oversized{};
template<class Int>struct Exact{
  using Item=pair<int,Int>;
  vector<vector<Item>> piv;
  vector<Item> v,w;
  int rank=0,stop;
  Exact(int k,int cap):piv(D[n][k]),stop(cap){}
  bool add(const int *p,int len){
    columns++;v.clear();
    for(int i=0;i<len;i++){int z=row[abs(p[i])-1];if(z>=0)v.emplace_back(z,p[i]<0?-1:1);}
    sort(v.begin(),v.end(),[](const Item&a,const Item&b){return a.first<b.first;});
    while(!v.empty()){
      auto &q=piv[v[0].first];
      if(q.empty()){q=v;return ++rank==stop;}
      Int a=q[0].second,b=v[0].second;
      if constexpr(is_same_v<Int,ll>){
        ll g=gcd(a,b);a/=g;b/=g;
      }else{
        mpz_class g;mpz_gcd(g.get_mpz_t(),a.get_mpz_t(),b.get_mpz_t());a/=g;b/=g;
      }
      int i=1,j=1;w.clear();
      while(i<(int)v.size()||j<(int)q.size()){
        int x=i<(int)v.size()?v[i].first:DMAX,y=j<(int)q.size()?q[j].first:DMAX;
        int r=min(x,y);Int z=0;
        if(r==x)z+=a*v[i++].second;
        if(r==y)z-=b*q[j++].second;
        if(z!=0)w.emplace_back(r,z);
      }
      if(!w.empty()){
        Int g=abs(w[0].second);
        for(auto &x:w){
          if(g==1)break;
          if constexpr(is_same_v<Int,ll>)g=gcd(g,x.second);
          else mpz_gcd(g.get_mpz_t(),g.get_mpz_t(),x.second.get_mpz_t());
        }
        if(g>1)for(auto &x:w)x.second/=g;
        if constexpr(is_same_v<Int,ll>)for(auto &x:w)if(abs(x.second)>1000000000LL)throw Oversized{};
      }
      v.swap(w);
    }
    return false;
  }
};
// The sign of a nonzero position stores its coefficient and its absolute
// value minus one is a vertex mask. Skip rows containing the first vertex.
template<class Space>bool enumerate(Space &space,int S,int k,const int *v,int len){
  if(!k)return space.add(v,len);
  if(pc(S)<2*k)return false;
  for(int a=S;a;a&=a-1){
    int u=a&-a,T=a-u;if(pc(T)<2*k-1)break;
    for(int b=adj[low(u)]&T;b;b&=b-1){
      int w=b&-b,next[1<<K];int nz=0;
      for(int j=0;j<len;j++){
        int z=v[j];next[nz++]=z>0?z+w:z-w;
        if(u!=1)next[nz++]=z>0?-z-u:-z+u;
      }
      if(enumerate(space,T^w,k-1,next,nz))return true;
    }
  }
  return false;
}
static Parity parity;
int lower(int k,int target){
  if(!target)return 0;
  parityCalls++;parity.reset(k,target);int one=1;
  enumerate(parity,all,k,&one,1);return parity.rank;
}
int rational(int k,int cap){
  if(!cap)return 0;qCalls++;int one=1;
  try{
    Exact<ll> q(k,cap);enumerate(q,all,k,&one,1);return q.rank;
  }catch(const Oversized&){
    bigCalls++;Exact<mpz_class> q(k,cap);enumerate(q,all,k,&one,1);return q.rank;
  }
}
void printVector(const char* line,const A& x){
  printf("%s 1 %d",line,n-1);for(int i=2;i<=n/2&&x[i];i++)printf(" %d",x[i]);puts("");
}
void check(const char *line,bool audit,bool show){
  decode(line);A lo{},hi{};bool full[K+1]={},ran=false;ll old=qCalls;
  int r=n-1;lo[0]=hi[0]=1;lo[1]=hi[1]=r;
  for(int j=2;j<=n/2;j++)hi[j]=D[n][j];
  auto tighten=[&](){
    if(!ran){
      ran=true;const auto& up=upper(all);
      for(int j=2;j<=n/2;j++)hi[j]=min(hi[j],up[j]);
    }
    for(int j=2;j<=n/2;j++){
      hi[j]=min(hi[j],hi[j-1]*D[n][j]/D[n][j-1]);assert(hi[j]>=lo[j]);
    }
  };
  auto get=[&](int j){
    if(lo[j]==hi[j])return;
    if(!full[j]){lo[j]=lower(j,hi[j]);full[j]=true;}
    if(lo[j]!=hi[j])lo[j]=hi[j]=rational(j,hi[j]);
    tighten();
  };
  auto ok=[&](int k,ll x){
    return 1LL*k*(r-k)*x*x>=1LL*(k+1)*(r-k+1)*hi[k-1]*hi[k+1]
       || 1LL*k*(r-k)*x*D[n][k]>=1LL*(k+1)*(r-k+1)*hi[k-1]*D[n][k+1];
  };
  bool failed=false;
  for(int k=3;k<n/2;k++){
    if(!hi[k+1])break;tests[k]++;
    if(!ok(k,lo[k])){
      int l=lo[k],h=hi[k]+1;
      while(l+1<h){int x=(l+h)/2;if(ok(k,x))h=x;else l=x;}
      int target=min(hi[k],h);
      lo[k]=lower(k,target);full[k]=lo[k]<target||lo[k]==hi[k];
    }
    if(ok(k,lo[k]))continue;
    tighten();if(ok(k,lo[k]))continue;
    flows[k]++;
    get(k-1);if(ok(k,lo[k]))continue;
    get(k);if(ok(k,lo[k]))continue;
    get(k+1);if(ok(k,lo[k]))continue;
    failed=true;break;
  }
  if(!ran)fast++;else if(old==qCalls)bounded++;else qneeded++;
  if(audit||failed||show){
    audited++;tighten();A direct{1,r};
    for(int j=2;j<=n/2;j++){
      direct[j]=rational(j,D[n][j]);
      assert(lo[j]<=direct[j]&&direct[j]<=hi[j]);
    }
    bool bad=false;
    for(int k=1;k<n/2;k++){
      ll d=1LL*k*(r-k)*direct[k]*direct[k]-1LL*(k+1)*(r-k+1)*direct[k-1]*direct[k+1];
      if(d<0){printf("NEGATIVE k=%d delta=%lld ",k,d);bad=true;}
    }
    if(bad||show)printVector(line,direct);
    if(bad){fflush(stdout);exit(30);}
    assert(!failed);
  }
}
void report(const char* text){
  printf("%s n=%d graphs=%lld fast=%lld bounded=%lld Qneeded=%lld audits=%lld parity=%lld exact=%lld gmp=%lld columns=%lld cpu=%.3f wall=%.3f\n",
    text,n,processed,fast,bounded,qneeded,audited,parityCalls,qCalls,bigCalls,columns,cpu(),wall());fflush(stdout);
}
int main(int argc,char **argv){
  fraction=argc>1?max(.005,min(.23,atof(argv[1]))):.03;
  int audit=argc>2?atoi(argv[2]):0,period=argc>3?atoi(argv[3]):10000;
  bool show=argc>4&&atoi(argv[4]);
  init();char line[128];
  while(fgets(line,sizeof(line),stdin)){
    line[strcspn(line,"\r\n")]=0;if(!line[0])continue;
    check(line,audit>0&&processed%audit==0,show);
    processed++;pace();
    if(period>0&&processed%period==0)report(line);
  }
  report("FINISHED");return 0;
}
