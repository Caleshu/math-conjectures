// Vertex-cover size 4: a triangular lower bound, harmonic upper bounds.
#include "poly15.hpp"
static int inv[101],neit[24][16];
int singleton=1|2|8|128;
static unsigned long long ncases=0,failures=0,visited=0,markcases=0;
static int nnmax=0,mfail[30]={},mok[30]={};
struct Harm{
  int m,d;
  vector<vector<pair<int,int>>> piv;
  vector<int> v;
  int dim=0,mc=0;
  Harm(int n,int k):m(n),d(k),piv(bc[n][k-1]),v(bc[n][k-1]){}
  static int rankindex(int x){
    int p=0,i=0;for(;x;x&=x-1)p+=bc[__builtin_ctz(x)][++i];
    return p;
  }
  void accept(int X){
    assert(pop(X)==d);
    mc++;
    if(d==1){dim=mc-1;return;}
    int first=v.size(),last=0;
    for(int x=X;x;x&=x-1){
      int i=rankindex(X^(x&-x));v[i]=1;first=min(first,i);last=max(last,i);
    }
    for(int i=first;i<=last;i++)if(v[i]){
      auto &p=piv[i];
      if(p.empty()){
        int a=inv[v[i]];
        for(int j=i;j<=last;j++)if(v[j]){p.push_back({j,v[j]*a%101});v[j]=0;}
        return;
      }
      int a=101-v[i];last=max(last,p.back().first);
      for(auto [j,b]:p)v[j]=(v[j]+a*b)%101;
    }
    dim++;
  }
};
static inline int bitid(int q){return 1<<(q-1);}
struct Core{
  Graph g;int edgecode=0,supp=0;
  int lo[128]={},hi[128]={},h2[128]={};
  int r3,n;
  void init(int edges,int supp0){
    g=Graph{};g.n=4;edgecode=edges;supp=supp0;
    for(int i=0,p=0;i<4;i++)for(int j=0;j<i;j++,p++)if(edges>>p&1)g.edge(i,j);
    for(int m=supp;m;m&=m-1)append(1+__builtin_ctz(m));
    n=g.n;
  }
  void append(int type){
    int j=g.n++;n=g.n;assert(n<=20);
    for(int i=type;i;i&=i-1)g.edge(j,__builtin_ctz(i));
  }
  int h3low(int sig)const{
    if(!sig)return 0;
    int s=pop(__builtin_ctz(sig));
    if(s==0)return r3;
    if(s==3)return 1;
    if(s==4)return 0;
    if(s==1){
      ES.clear();cap[2]=10000;Poly h={};Elem t={0,1};
      for(int m=sig;m;m&=m-1)
        enumerateAll(g,((1<<n)-1)^__builtin_ctz(m),0,&t,1,h,2);
      return h[2];
    }
    Graph U;U.n=n;
    for(int m=sig;m;m&=m-1){
      int R=__builtin_ctz(m);
      for(int j=0;j<n;j++)if(!(R>>j&1))U.adj[j]|=g.adj[j]&~R;
    }
    return U.rank1();
  }
  void acceptSets(Harm&h,int sig,int P,int j,int d)const{
    for(int t=sig;t;t&=t-1)h.accept(P|(15^__builtin_ctz(t)));
    if(d>0)for(int i=j;i<n;i++){
      int newSig=transpose4(sig,g.adj[i]);
      if(newSig)acceptSets(h,newSig,P|(1<<i),i+1,d-1);
    }
  }
  int h4up(int sig)const{
    if(!sig)return 0;
    int d=4-pop(__builtin_ctz(sig));
    if(!d)return 1;
    if(n<2*d)return 0;
    Harm h(n,d);acceptSets(h,sig,0,4,d);
    return h.dim;
  }
  bool test(int active){
    r3=hilbert(g,3)[3];int single[4]={},p=n;
    for(int i=4;i<n;i++)if(pop(g.adj[i])==1){single[__builtin_ctz(g.adj[i])]++;p--;}
    int base2=chooseInt(p,2)-p+(n-p)*(p-2);
    for(int i=0;i<4;i++)for(int j=0;j<i;j++)base2+=single[i]*single[j];
    for(int i=0;i<(int)sigs.size();i++){
      int sig=sigs[i],s=sig?pop(__builtin_ctz(sig)):8;
      lo[i]=h3low(sig);hi[i]=h4up(sig);
      h2[i]=s==0?base2:s==1?n-1-(pop(sig)==1?1+single[__builtin_ctz(__builtin_ctz(sig))]:0):s==2?1:0;
    }
    for(int i=0;i<offset[5];i++){
      int cid=signatures[i];ctr.lo3[i]=lo[cid];ctr.hi2[i]=h2[cid];ctr.hi4[i]=hi[cid];
    }
    return ctr.test(n-1,active);
  }
  bool cover(int active,int depth){
    visited++;nnmax=max(nnmax,n);
    if(test(active)){mok[n]++;return true;}
    int reason=ctr.bad;mfail[n]++;
    if(depth==0||n>=19||reason==0){
      if(markcases++<40)printf("unresolved e=%d supp=%x n=%d active=%x bad=%x H2=%d L3=%d U4=%d\n",edgecode,supp,n,active,reason,h2[signatures[0]],r3,hi[signatures[0]]);
      return false;
    }
    int type=0;
    for(int t=reason;t;t>>=4)if(pop(t&15)>pop(type))type=t&15;
    assert(type&&(bitid(type)&active));
    Core b=*this;b.append(type);
    return cover(active^bitid(type),depth-1)&&b.cover(active,depth-1);
  }
};
static void permutations(){
  vector<int> v={0,1,2,3};int r=0;
  do{
    for(int i=1;i<16;i++)for(int j=0;j<4;j++)if(i>>j&1)neit[r][i]|=1<<v[j];
    r++;
  }while(next_permutation(v.begin(),v.end()));
  for(int i=1;i<101;i++)for(int j=1;j<101;j++)if(i*j%101==1)inv[i]=j;
}
static bool canonical(int e,int X){
  int key=(X<<6)+e;
  for(int i=1;i<24;i++){
    int ee=0;
    for(int u=1,p=0;u<4;u++)for(int v=0;v<u;v++,p++)if(e>>p&1){
      int m=neit[i][(1<<u)|(1<<v)],k=31-__builtin_clz(m),l=__builtin_ctz(m);
      ee|=1<<(k*(k-1)/2+l);
    }
    int z=0;for(int x=X;x;x&=x-1)z|=bitid(neit[i][1+__builtin_ctz(x)]);
    if((z<<6)+ee<key)return false;
  }
  return true;
}
int main(int argc,char **argv){
  fraction=argc>1?atof(argv[1]):.03;
  int depth=argc>2?atoi(argv[2]):0;
  init15();permutations();
  for(int X=0;X<32768;X++)if(!(X&singleton)){
    for(int e=0;e<64;e++){
      Core a;a.init(e,X);if(a.g.rank1()!=a.n-1)continue;
      bool skip=false;
      for(int j=e;j;j&=j-1){Core b;b.init(e^(j&-j),X);if(b.g.rank1()==b.n-1){skip=true;break;}}
      if(skip||!canonical(e,X))continue;
      ncases++;if(!a.cover(X|singleton,depth))failures++;
      if(ncases%50==0) {printf("at %llu fail %llu cpu %.3f\n",ncases,failures,cpu());fflush(stdout);}
      pace();
    }
  }
  for(int i=4;i<=nnmax;i++)printf("n=%d passed=%d needs_more=%d\n",i,mok[i],mfail[i]);
  printf("FINISHED templates=%llu unproved=%llu visited=%llu comparisons=%llu cpu=%.3f wall=%.3f\n",ncases,failures,visited,ctr.checked,cpu(),wall());
  return failures?3:0;
}
