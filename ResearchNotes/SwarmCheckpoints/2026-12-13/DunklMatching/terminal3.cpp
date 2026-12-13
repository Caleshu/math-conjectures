// All connected graphs with a set S of three vertices such that G-S
// has at most one nontrivial component, of order at most three.
// Uses sparse_rank.hpp. Implements the binomial-coefficient proof in the note.
#include "sparse_rank.hpp"
#include <unordered_map>
using Multi=array<int,7>;
struct ProductTerm{int id,mult;};
static vector<Multi> alpha;
static vector<int> weights,support;
static int ix[1<<21],mono[9];
static int predecessor[3432][7];
static vector<ProductTerm> table[120][120];
static ll hist[8],states=0,bases=0,coeffs=0,neg=0,audits=0,topchecks=0;
static int pattern=0,startpat=0,stopat=5;
int id(const Multi&a){int code=0;for(int j=6;j>=0;j--)code=(code<<3)|a[j];return code;}
void genmulti(int i,int w,Multi a){
  if(i==7){
    if(w)return;
    ix[id(a)]=(int)alpha.size();
    int u=0,t=0;for(int j=0;j<7;j++){if(a[j])u|=1<<j;t+=a[j];}
    alpha.push_back(a);support.push_back(u);weights.push_back(t);return;
  }
  for(int b=0;b<=w;b++){a[i]=b;genmulti(i+1,w-b,a);}
}
void genproduct(int i,int j,int v,Multi a,int mult){
  if(v==7){table[i][j].push_back({ix[id(a)],mult});return;}
  int b=alpha[i][v],c=alpha[j][v];
  for(int k=max(b,c);k<=b+c;k++){
    a[v]=k;
    genproduct(i,j,v+1,a,mult*chooseInt(k,b)*chooseInt(b,b+c-k));
  }
}
static bool match3[120];
bool inject(const Multi&x,int taken=0){
  for(int i=0;i<7;i++)if(x[i]){
    Multi y=x;y[i]--;
    for(int u=(i+1)&~taken;u;u&=u-1)
      if(inject(y,taken|(u&-u)))return true;
    return false;
  }
  return true;
}
void prepare(){
  Multi zero={};
  for(int t=0;t<=7;t++){genmulti(0,t,zero);mono[t]=(int)alpha.size();}
  assert(mono[3]==120&&mono[7]==3432);
  for(int i=0;i<mono[7];i++)for(int j=0;j<7;j++)if(alpha[i][j]){
    Multi a=alpha[i];a[j]--;predecessor[i][j]=ix[id(a)];assert(predecessor[i][j]<i);
  }
  for(int i=0;i<120;i++){
    match3[i]=inject(alpha[i]);
    for(int j=0;j<120;j++)genproduct(i,j,0,zero,1);
  }
}
struct Trial{
  Graph F;
  int coreid,frank;
  unordered_map<int,Poly> saved;
  Graph build(Multi box,int removed)const{
    Graph g;int ids[6]={};
    for(int j=0;j<F.n;j++)if(!(removed>>j&1))ids[j]=g.n++;
    for(int j=1;j<F.n;j++)if(!(removed>>j&1))
      for(int i=0;i<j;i++)if((F.adj[i]>>j&1)&&!(removed>>i&1))g.edge(ids[i],ids[j]);
    for(int j=0;j<7;j++){
      int neigh=(j+1)&~removed;
      if(!neigh)continue;
      for(int count=0;count<box[j];count++){
        int a=g.n++;
        for(int i=neigh;i;i&=i-1)g.edge(a,ids[__builtin_ctz(i)]);
      }
    }
    return g;
  }
  Poly full(Multi x,int removed=0){
    // Multiplicities of the singleton types can be eliminated by a leaf recurrence.
    for(int j=0;j<7;j++)if(x[j]){
      int a=(j+1)&~removed;
      if((a&(a-1))==0){
        int b=x[j];x[j]=0;auto v=full(x,removed);
        if(a)addp(v,timesT(full(x,removed|a)),b);return v;
      }
    }
    // Pair multiplicity three or more can be reduced using constant second differences.
    for(int j=0;j<7;j++)if(x[j]>=3&&__builtin_popcount(j+1)==2){
      int b=x[j]-1;
      x[j]=1;auto v=full(x,removed);x[j]=2;auto w=full(x,removed);
      x[j]=0;auto z=full(x,removed|(j+1));
      addp(w,v,-1);addp(v,w,b);addp(v,timesT(timesT(z)),b*(b-1)/2);return v;
    }
    int key=(id(x)<<3)+removed;
    auto found=saved.find(key);
    if(found!=saved.end())return found->second;
    auto h=hilbert(build(x,removed));
    saved.emplace(key,h);return h;
  }
  void certify(int pm,int triple){
    Multi box={};
    box[2]=pm&1;box[4]=(pm>>1)&1;box[5]=(pm>>2)&1;box[6]=triple;
    Graph G=build(box,0);
    if(G.rank1()!=G.n-1)return;
    int R=G.n-1;
    int active=1+2+8;
    for(int i=0;i<7;i++)if(box[i]&&(i!=6||box[i]==3))active|=1<<i;
    int vars=__builtin_popcount(active);
    hist[vars]++;states++;
    Poly A[120]={},evals[120]={};
    int nonzero[120],len=0;
    for(int i=0;i<mono[3];i++){
      if(support[i]&~active)continue;
      if(weights[i]==3){
        if(match3[i])A[i]={0,0,0,1,frank};
      }else{
        Multi x=box;for(int j=0;j<7;j++)x[j]+=alpha[i][j];
        evals[i]=A[i]=full(x);
        // Newton forward coefficients in the multivariate binomial basis.
        for(int s=0;s<i;s++){
          int mult=1;
          for(int j=0;j<7&&mult;j++)mult*=chooseInt(alpha[i][j],alpha[s][j]);
          if(mult)addp(A[i],A[s],-mult);
        }
      }
      for(int j=0;j<=4;j++)assert(abs(A[i][j])<=100000);
      if(A[i][2]||A[i][3]||A[i][4])nonzero[len++]=i;
    }
    // A few checks at higher multiplicities, outside the interpolation grid.
    if(states%19==1){
      Multi x=box;
      for(int j=0;j<7;j++)if(active>>j&1)x[j]+=(states*17+11*j)%3;
      auto g=build(x,0);
      if(g.n<=17){
        Poly h={};
        for(int i=0;i<120;i++){
          int mult=1;
          for(int j=0;j<7&&mult;j++)mult*=chooseInt(x[j]-box[j],alpha[i][j]);
          if(mult)addp(h,A[i],mult);
        }
        assert(h==hilbert(g));audits++;
      }
    }
    ll D[3432]={},V[3432]={};
    for(int ii=0;ii<len;ii++)for(int jj=0;jj<=ii;jj++){
      int i=nonzero[ii],j=nonzero[jj];
      ll U=3*A[i][3]*A[j][3]*(i==j?1:2);
      ll B=4*(A[i][2]*A[j][4]+(i==j?0:A[j][2]*A[i][4]));
      if(!U&&!B)continue;
      for(auto z:table[i][j]){D[z.id]+=(U-B)*z.mult;V[z.id]+=B*z.mult;}
    }
    for(int i=0;i<mono[7];i++)if(!(support[i]&~active)){
      ll c=(R-3+weights[i])*D[i]-V[i];
      for(int j=0;j<7;j++)if(alpha[i][j])
        c+=alpha[i][j]*D[predecessor[i][j]];
      coeffs++;
      if(c<0&&++neg<=16){
        printf("UNCERTIFIED F=%d base=%d pm=%d triple=%d alpha=",pattern,coreid,pm,triple);
        for(int v:alpha[i])printf("%d",v);
        printf(" diff=%lld\n",c);fflush(stdout);
      }
    }
    pace();
  }
};
int packed(const Graph &G,const vector<int> &perm){
  int y=0;
  for(int j=1;j<G.n;j++)for(int i=0;i<min(j,3);i++)y=2*y+((G.adj[perm[i]]>>perm[j])&1);
  return y;
}
void runpattern(int p){
  int f=(p==0?0:p==1?2:3),n=3+f;
  for(int mask=0;mask<(1<<(3+3*f));mask++){
    Graph g;g.n=n;
    for(int j=1,b=0;j<n;j++)for(int i=0;i<min(j,3);i++,b++)if(mask>>b&1)g.edge(i,j);
    if(f>=2)g.edge(3,4);
    if(f>=3)g.edge(4,5);
    if(p==3)g.edge(3,5);
    if(f>0&&mask<8)continue;
    vector<int> v(n);iota(v.begin(),v.end(),0);
    int z=packed(g,v);
    bool best=true;
    do{
      do{
        if(p==2&&v[4]!=4)continue;
        if(packed(g,v)<z){best=false;break;}
      }while(next_permutation(v.begin()+3,v.end()));
      if(!best)break;
    }while(next_permutation(v.begin(),v.begin()+3));
    if(!best)continue;
    Trial t;t.F=g;t.frank=max(f-1,0);t.coreid=mask;
    bases++;
    for(int pm=0;pm<8;pm++)for(int tr=0;tr<4;tr++)t.certify(pm,tr);
  }
}
int main(int argc,char**argv){
  if(argc>1)fraction=max(.01,min(.22,atof(argv[1])));
  prepare();
  for(pattern=0;pattern<4;pattern++){
    runpattern(pattern);
    printf("through F=%d bases=%lld states=%lld comparisons=%lld negative=%lld direct=%lld rankgraphs=%lld cols=%lld max=%lld cpu=%.3f wall=%.3f\n",pattern,bases,states,coeffs,neg,audits,nmat,columns,maxval,cpu(),wall());fflush(stdout);
  }
  printf("active-variable histogram");for(int i=0;i<8;i++)printf(" %lld",hist[i]);puts("");
  return neg?3:0;
}
