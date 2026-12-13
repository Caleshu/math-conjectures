// Computer-assisted proof at matching number four. Build with assertions.
// For s=1,2,3 read graph6 lines for F with no isolated vertices. For s=4 no input.
// Arguments: size of S, processor fraction, optional bound on splitting depth.
#include "polya.hpp"

static int s,depth,ntypes,singletons;
static ll cases=0,fails=0,visited=0,terminals=0,unresolved=0;
static int seenN[21]={},splitN[21]={},cntF[12]={},maxdepth=0;
static int neit[24][16],nperm=0;

static void enumerateProjected(const Graph&g,int avail,int mask,int need,
                               const Elem*col,int count){
  if(!need){
    ES.add(col,count);
    if(mask){
      Elem d[32];int w=0;
      for(int t=mask;t;t&=t-1)for(int j=0;j<count;j++){
        d[w++]={col[j].row^(t&-t),col[j].coef};
      }
      ES.add(d,w);
    }
    return;
  }
  if(pop(avail)<2*need)return;
  for(int l=avail;l;l&=l-1){
    int a=__builtin_ctz(l),rem=l&(l-1);
    for(int v=rem&g.adj[a];v;v&=v-1){
      int b=v&-v;
      Elem w[16];int len=0;
      for(int j=0;j<count;j++){
        w[len++]={col[j].row|(1<<a),col[j].coef};
        w[len++]={col[j].row|b,-col[j].coef};
      }
      enumerateProjected(g,rem^b,mask,need-1,w,len);
    }
  }
}
// For k=3 the required certificate is a lower bound with mask zero.
// For k=2,4 compute the exact dimension of the kernel of D on Q.
static int bound(const Graph&g,int k,int sig,int canuse){
  if(!sig)return 0;
  int d=k-pop(__builtin_ctz(sig));
  if(d<0||2*d>g.n)return 0;
  if(!d)return 1;
  assert(g.n<=19);
  ES.clear();
  for(int y=sig;y;y&=y-1){
    int R=__builtin_ctz(y);
    int Bmax=k==3?0:canuse&~R;
    for(int B=Bmax;;B=(B-1)&Bmax){
      if(pop(B)<=d){
        Elem init={B,1};
        enumerateProjected(g,((1<<g.n)-1)^(R|B),B,d-pop(B),&init,1);
      }
      if(!B)break;
    }
  }
  int out=0;
  for(int v:ES.touched){
    int t=pop(v);assert(t==d||t==d-1);out+=(t==d?1:-1);
  }
  assert(out>=0&&out<=chooseInt(g.n,d)-chooseInt(g.n,d-1));return out;
}
struct State{
  Graph g;
  int Q,E,Z;
  int lo[128]={},u2[128]={},u4[128]={};
  void append(int x){
    int j=g.n++;assert(g.n<=19);
    for(int u=x;u;u&=u-1)g.edge(j,__builtin_ctz(u));
  }
  void init(const Graph &f,int q,int e,int z){
    g=f;Q=q;E=e;Z=z;
    for(int i=0,p=0;i<s;i++)for(int j=0;j<i;j++,p++)if(e>>p&1)g.edge(i,j);
    for(int h=z;h;h&=h-1){
      int p=__builtin_ctz(h);g.edge(p%s,s+p/s);
    }
    for(int i=q;i;i&=i-1)append(1+__builtin_ctz(i));
  }
  bool prove(int active,int left){
    visited++;seenN[g.n]++;maxdepth=max(maxdepth,depth-left);
    int canuse=0;for(int x=active;x;x&=x-1)canuse|=1+__builtin_ctz(x);
    Graph comp=g;
    // Only the second-degree upper bound uses the full clique on S.
    for(int i=0;i<s;i++)for(int j=0;j<i;j++)comp.edge(i,j);
    bool done[128]={};
    for(int i:actual(active)){
      if(mon[i].len>4)break;
      int sig=mon[i].sig,c=signatures[i];
      if(!done[c]){
        done[c]=true;
        lo[c]=bound(g,3,sig,canuse);
        u2[c]=bound(comp,2,sig,canuse);
        u4[c]=bound(g,4,sig,canuse);
      }
      ctr.lo3[i]=lo[c];ctr.hi2[i]=u2[c];ctr.hi4[i]=u4[c];
    }
    bool ok=allcoeff(g.n-1,active);pace();
    if(ok){terminals++;return true;}
    int reason=ctr.bad;
    if(!left||g.n==19||reason==0){
      if(unresolved++<12)printf("uncertified n=%d Q=%x E=%x Z=%x active=%x index=%x bounds=%d,%d,%d\n",g.n,Q,E,Z,active,reason,u2[signatures[0]],lo[signatures[0]],u4[signatures[0]]);
      return false;
    }
    int type=0;
    for(int x=reason;x;x>>=4)if(pop(x&15)>pop(type))type=x&15;
    int bit=1<<(type-1);assert(active&bit);
    State b=*this;b.append(type);splitN[g.n]++;
    return prove(active^bit,left-1)&&b.prove(active,left-1);
  }
};
static void perms(){
  vector<int> v(s);iota(v.begin(),v.end(),0);
  do{
    int r=nperm++;for(int i=1;i<(1<<s);i++)for(int j=0;j<s;j++)if(i>>j&1)
      neit[r][i]|=1<<v[j];
  }while(next_permutation(v.begin(),v.end()));
}
static bool first(int q,int e,int z){
  for(int i=1;i<nperm;i++){
    int qq=0,ee=0,zz=0;
    for(int x=q;x;x&=x-1)qq|=1<<(neit[i][1+__builtin_ctz(x)]-1);
    if(qq<q)return false;if(qq>q)continue;
    for(int x=z;x;x&=x-1){
      int p=__builtin_ctz(x);
      zz|=neit[i][1<<(p%s)]<<(p-p%s);
    }
    if(zz<z)return false;if(zz>z)continue;
    for(int u=1,p=0;u<s;u++)for(int v=0;v<u;v++,p++)if(e>>p&1){
      int M=neit[i][(1<<u)|(1<<v)],a=31-__builtin_clz(M),b=__builtin_ctz(M);
      ee|=1<<(a*(a-1)/2+b);
    }
    if(ee<e)return false;
  }
  return true;
}
static void checkF(Graph f){
  int m=f.n-s,capacity=0;
  for(int S=((1<<m)-1)<<s;S;){
    int q=S&-S;S-=q;int c=0;
    while(q){
      int t=__builtin_ctz(q);q&=q-1;int r=f.adj[t]&S;q|=r;S-=r;c++;
    }
    assert(c>=2);capacity+=c/2;
  }
  if(capacity!=4-s)return;
  cntF[m]++;
  for(int q=0;q<(1<<ntypes);q++)if(!(q&singletons))
    for(int z=0;z<(1<<(s*m));z++)
      for(int e=0;e<(1<<(s*(s-1)/2));e++){
        if(!first(q,e,z))continue;
        State a;a.init(f,q,e,z);
        if(a.g.rank1()!=a.g.n-1)continue;
        bool minimal=true;
        for(int j=e;j;j&=j-1){
          State b;b.init(f,q,e^(j&-j),z);
          if(b.g.rank1()==b.g.n-1){minimal=false;break;}
        }
        if(!minimal)continue;
        cases++;
        if(!a.prove(q|singletons,depth))fails++;
        if(cases%20000==0){printf("progress s=%d cases=%lld fails=%lld cpu=%.3f\n",s,cases,fails,cpu());fflush(stdout);}
      }
}
int main(int argc,char **argv){
  assert(argc>=3);s=atoi(argv[1]);fraction=max(.005,min(.23,atof(argv[2])));depth=argc>=4?atoi(argv[3]):9;
  assert(1<=s&&s<=4);
  ntypes=(1<<s)-1;for(int j=0;j<s;j++)singletons|=1<<((1<<j)-1);
  init15();perms();
  if(s==4){Graph f;f.n=4;checkF(f);}
  else {
    char line[128];
    while(fgets(line,sizeof(line),stdin)){
      line[strcspn(line,"\r\n")]=0;if(!line[0])continue;
      int m=line[0]-63;assert(m>=2*(4-s)&&m<=3*(4-s));
      Graph f;f.n=s+m;
      for(int j=1,p=0;j<m;j++)for(int i=0;i<j;i++,p++)if((line[1+p/6]-63)>>(5-p%6)&1)f.edge(s+i,s+j);
      checkF(f);pace();
    }
  }
  printf("F");for(int i=0;i<=9;i++)printf(" %d",cntF[i]);puts("");
  printf("FINISHED s=%d templates=%lld unproved=%lld nodes=%lld final_nodes=%lld depth=%d comparisons=%llu Qcolumns=%lld max_coeff=%lld cpu=%.3f wall=%.3f\n",s,cases,fails,visited,terminals,maxdepth,ctr.checked,columns,maxval,cpu(),wall());
  return fails?3:0;
}
