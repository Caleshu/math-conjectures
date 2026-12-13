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
struct Stats{
  long long test=0,equal=0,bad=0,ln=0,ld=1;
  string arg;
  void add(int k,const string&line,int a,int b,int c, int r){
    long long l=1LL*k*(r-k)*b*b,u=1LL*(k+1)*(r-k+1)*a*c;
    test++;equal+=l==u;bad+=l<u;
    if(!ln||l*ld<u*ln){ln=l;ld=u;arg=line+" |";for(int i=0;i<=nu;i++) arg+=" "+to_string(h[i]);}
    if(l<u){printf("FAIL %s k=%d %lld %lld\n",line.c_str(),k,l,u);fflush(stdout);}
  }
} st[K];
void output(){
  printf("n=%d graphs=%lld bounds_only=%lld rankQ=%lld gmp=%lld cpu=%.3f wall=%.3f\n",n,graphs,automatic,nrank,ngmp,cpu(),wall());
  for(int k=1;k<K;k++)if(st[k].test){
    auto &s=st[k];auto g=gcd(s.ln,s.ld);
    printf("k=%d tests=%lld ties=%lld bad=%lld min=%lld/%lld witness=%s\n",k,s.test,s.equal,s.bad,s.ln/g,s.ld/g,s.arg.c_str());
  }
  fflush(stdout);
}
int main(int argc, char**argv){
  bool bounds=argc>1&&strcmp(argv[1],"bounds")==0;
  bool print=argc>1&&strcmp(argv[1],"show")==0;
  if(argc>2)frac=max(.01,min(.25,atof(argv[2])));
  char line[260];
  while(fgets(line,sizeof(line),stdin)){
    line[strcspn(line,"\r\n")]=0;
    if(!line[0]) continue;
    if(n!=line[0]-63){assert(!n);init(line[0]-63);}
    int parts[N];iota(parts,parts+n,0);int r=0;u64 graph=0;
    for(int j=1,l=0;j<n;j++)for(int i=0;i<j;i++,l++)if(((line[1+l/6]-63)>>(5-l%6))&1){
      graph|=(u64)1<<l;
      int a=parts[i],b=parts[j];if(a!=b){r++;for(int x=0;x<n;x++)if(parts[x]==a)parts[x]=b;}
    }
    h[0]=1;h[1]=r;nu=(r>0);
    int ub[K+1]={1,r};
    for(int k=2;k<=n/2;k++){
      sel[k].clear();for(auto &c:cols[k])if((c.need&graph)==c.need)sel[k].push_back(&c);
      ub[k]=min(dim[k],(int)sel[k].size());
      if(!ub[k])break;
      nu=k;
    }
    bool shortcut=bounds&&n<=10;
    if(shortcut)for(int k=2;k<nu;k++){
      int need=1;while(k*(r-k)*need*need<(k+1)*(r-k+1)*ub[k-1]*ub[k+1])need++;
      if(need>ub[k]||mod2rank(k,need)<need){shortcut=false;break;}
    }
    if(shortcut)automatic++;
    else {
      for(int k=2;k<=nu;k++)h[k]=rankQ(k);
      for(int k=1;k<nu;k++)st[k].add(k,line,h[k-1],h[k],h[k+1],r);
      if(print){printf("%s",line);for(int j=0;j<=nu;j++)printf(" %d",h[j]);puts("");}
    }
    graphs++;if(graphs%32==0)pace();
    if(graphs%500000==0)output();
  }
  output();
}
