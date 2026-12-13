#include "poly15.hpp"
static int inv[101],diml[128],dimu[128],dimh[128];
static int neit[24][16];
struct Anchor{
  Graph g;
  int cells[4]={};
  int D2,D3;
  int layer3(int sig){
    if(!sig)return 0;
    int s=pop(__builtin_ctz(sig));
    if(s==0)return D3;
    if(s==3)return 1;
    if(s==4)return 0;
    if(s==1){
      ES.clear();cap[2]=1000;Poly h={};Elem t={0,1};
      for(int m=sig;m;m&=m-1)
        enumerateAll(g,((1<<7)-1)^__builtin_ctz(m),0,&t,1,h,2);
      return h[2];
    }
    Graph U;U.n=7;
    for(int m=sig;m;m&=m-1){
      int R=__builtin_ctz(m);
      for(int j=0;j<7;j++)if(!(R>>j&1))U.adj[j]|=g.adj[j]&~R;
    }
    return U.rank1();
  }
  int sup4(int sig){
    if(!sig)return 0;
    int s=pop(__builtin_ctz(sig));
    if(s==4)return 1;
    if(s==0)return 0;
    int d=4-s;int dim=0;
    int piv[128][128]={};
    for(int X=1;X<128;X++){
      if(pop(X)!=d)continue;
      int t=sig;
      for(int r=X>>4;r;r&=r-1)t=transpose4(t,cells[__builtin_ctz(r)]);
      if(!(t>>(15^(X&15))&1))continue;
      int row[128]={};
      for(int x=X;x;x&=x-1)row[X-(x&-x)]=1;
      dim++;
      for(int i=0;i<128;i++)if(row[i]){
        if(!piv[i][i]){
          int c=inv[row[i]];
          for(int j=i;j<128;j++)piv[i][j]=row[j]*c%101;
          dim--;break;
        }
        int a=101-row[i];
        for(int j=i;j<128;j++)row[j]=(row[j]+a*piv[i][j])%101;
      }
    }
    return dim;
  }
  bool run(int edgecode,int a,int b,int c,int active=(1<<15)-1){
    g=Graph{};g.n=7;cells[0]=a;cells[1]=b;cells[2]=c;
    for(int i=0,jj=0;i<4;i++)for(int j=0;j<i;j++,jj++)if(edgecode>>jj&1)g.edge(i,j);
    for(int j=0;j<3;j++)for(int x=cells[j];x;x&=x-1)g.edge(j+4,__builtin_ctz(x));
    if(g.rank1()!=6)return true;
    Poly h=hilbert(g,3);D2=h[2];D3=h[3];
    for(int i=0;i<(int)sigs.size();i++){
      int s=sigs[i]?pop(__builtin_ctz(sigs[i])):8;
      diml[i]=layer3(sigs[i]);
      dimu[i]=sup4(sigs[i]);
      dimh[i]=s==0?14:s==1?6-(pop(sigs[i])==1):s==2?1:0;
    }
    for(int i=0;i<offset[5];i++){
      int cid=signatures[i];ctr.lo3[i]=diml[cid];ctr.hi2[i]=dimh[cid];ctr.hi4[i]=dimu[cid];
    }
    return ctr.test(6,active);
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
static bool canonical(int e,int a,int b,int c){
  int key=(e<<12)+(a<<8)+(b<<4)+c;
  for(int i=1;i<24;i++){
    int ee=0;
    for(int u=1,p=0;u<4;u++)for(int v=0;v<u;v++,p++)if(e>>p&1){
      int m=neit[i][(1<<u)|(1<<v)],k=31-__builtin_clz(m),l=__builtin_ctz(m);
      ee|=1<<(k*(k-1)/2+l);
    }
    int t[3]={neit[i][a],neit[i][b],neit[i][c]};sort(t,t+3);
    if((ee<<12)+(t[0]<<8)+(t[1]<<4)+t[2]<key)return false;
  }
  return true;
}
int main(int argc,char **argv){
  fraction=argc>1?atof(argv[1]):.03;
  init15();permutations();Anchor b;
  printf("signatures %lu terms %lu\n",sigs.size(),prod.size());
  if(argc>2){
    int ee=atoi(argv[2]);int x=atoi(argv[3]),y=atoi(argv[4]),z=atoi(argv[5]);
    bool r=b.run(ee,x,y,z);printf("e=%d a=%d b=%d c=%d result=%d bad=%x base=%d,%d\n",ee,x,y,z,r,ctr.bad,b.D2,b.D3);
    return 0;
  }
  int fail=0,ok=0;
  for(int e=63;e>=0;e--){
    int f=0,t=0;
    for(int a=1;a<=15;a++)for(int j=a;j<=15;j++)for(int k=j;k<=15;k++){
      if(!canonical(e,a,j,k))continue;
      bool r=b.run(e,a,j,k);
      if(b.g.rank1()!=6)continue;
      if(!r){
        fail++;f++;
        if(f<=8)printf("unresolved e=%d %d,%d,%d base=%d,%d bad=%x\n",e,a,j,k,b.D2,b.D3,ctr.bad);
      }else{ok++;t++;}
      pace();
    }
    if(t+f)printf("e=%d pass=%d notcertified=%d cum=%d,%d cpu=%.3f wall=%.3f\n",e,t,f,ok,fail,cpu(),wall());
    fflush(stdout);
  }
  printf("comparisons=%llu\n",ctr.checked);
}
