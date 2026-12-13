// Tutte witness of size at most two, in the remaining order-four cases.
// Build adjacent to certified.cpp. Use { geng -qd1 2; ... ; geng -qd1 6; } | ./twins
#define main certified_main
#include "certified.cpp"
#undef main
#include <unordered_map>
using ll=long long;
using Poly=array<ll,6>;
using Mask=uint64_t;
using std::unordered_map;
static unordered_map<Mask,Poly> cache;
static int tableC[11][11];
static ll hcalls=0,tests2=0,tests1=0,direct=0,negcnt=0,certs=0,components[11]={};
static inline Mask edge(int i,int j){if(i>j)swap(i,j);return 1ULL<<(j*(j-1)/2+i);}
Mask vee(int i){Mask t=0;for(int j=0;j<10;j++)if(i!=j)t|=edge(i,j);return t;}
static Mask stars[10];
Poly hilbert(Mask g){
  auto found=cache.find(g);
  if(found!=cache.end())return found->second;
  hcalls++;
  char code[10]={};code[0]=73;
  int p[10];iota(p,p+10,0);int r=0,act=0;
  for(int i=0;i<8;i++)code[i+1]=g6chunk((g>>(6*i))&63)+63;
  for(int j=0;j<10;j++){
    if(stars[j]&g)act++;
    for(int i=0;i<j;i++)if(g&edge(i,j)){
      int a=p[i],b=p[j];if(a!=b){r++;for(auto& x:p)if(x==a)x=b;}
    }
  }
  Poly h={1,r};
  for(int k=2;k<=act/2;k++){
    int ub=min(tableC[act][k]-tableC[act][k-1],selectMatchings(k,code));
    if(!ub)break;
    int lb=getmod<false>(k,ub);
    h[k]=lb==ub?lb:exact(k);
  }
  if(cache.size()>150000)cache.clear();
  cache.emplace(g,h);
  return h;
}
ll gap(Poly a,int r,int k=3){
  return k*(r-k)*a[k]*a[k]-(k+1)*(r-k+1)*a[k-1]*a[k+1];
}
void check(Mask H,int m){
  // H has m vertices 0,..,m-1, and distinguished vertices 0,1.
  Mask t=edge(0,m)|edge(1,m);
  Poly a=hilbert(H|t),b=hilbert(H|t|edge(0,m+1)|edge(1,m+1)),
       c=hilbert(H&~stars[0]&~stars[1]),p=hilbert(H&~stars[0]),q=hilbert(H&~stars[1]);
  assert(a[1]==m&&b[1]==m+1);
  ll arr[4][4][6]={};
  for(int x=0;x<4;x++)for(int y=0;y<4;y++)for(int u=0;u<6;u++){
    Poly h={};
    for(int k=0;k<=5;k++){
      h[k]=a[k]+u*(b[k]-a[k]);
      if(k>=1)h[k]+=x*p[k-1]+y*q[k-1];
      if(k>=2)h[k]+=(u*(u-1)/2+(u+1)*(x+y)+x*y)*c[k-2];
    }
    assert(h[1]==m+u+x+y&&h[5]==0);
    if(tests2%41==0&&m+x+y+u+1<=10){
      Mask G=H;
      for(int i=m;i<=m+u;i++)G|=edge(0,i)|edge(1,i);
      for(int i=m+u+1;i<=m+u+x;i++)G|=edge(0,i);
      for(int i=m+u+x+1;i<=m+u+x+y;i++)G|=edge(1,i);
      assert(h==hilbert(G));direct++;
    }
    arr[x][y][u]=gap(h,h[1]);
  }
  for(int s=1;s<=3;s++){
    for(int i=3;i>=s;i--)for(int j=0;j<4;j++)for(int u=0;u<6;u++)
      arr[i][j][u]-=arr[i-1][j][u];
    for(int i=3;i>=s;i--)for(int j=0;j<4;j++)for(int u=0;u<6;u++)
      arr[j][i][u]-=arr[j][i-1][u];
  }
  for(int s=1;s<=5;s++)for(int u=5;u>=s;u--)for(int i=0;i<4;i++)for(int j=0;j<4;j++)
    arr[i][j][u]-=arr[i][j][u-1];
  for(int x=0;x<4;x++)for(int y=0;y<4;y++)for(int u=0;u<6;u++){
    certs++;
    if(arr[x][y][u]<0&&++negcnt<=8)printf("uncertified G=%llu m=%d x=%d y=%d u=%d diff=%lld\n",(unsigned long long)H,m,x,y,u,arr[x][y][u]);
  }
  tests2++;if(tests2%16==0)pace();
}
void family(Mask F,int m,int *comp,int nc){
  components[m-2]++;
  for(int z=0;z<(1<<(2*(m-2)));z++){
    bool ok=true;
    for(int j=0;j<nc;j++)if(!(comp[j]&z)){ok=false;break;}
    if(!ok)continue;
    Mask H=F;
    for(int i=z;i;i&=i-1){
      int j=__builtin_ctz(i);
      H|=edge(j&1,2+(j>>1));
    }
    check(H,m);
    check(H|edge(0,1),m);
  }
}
void special(){
  for(int j=0;j<=3;j++){
    Mask F=0;
    for(int i=0;i<3;i++){
      int a=1+3*i;
      F|=edge(a,a+1)|edge(a+1,a+2);
      if(i<j)F|=edge(a,a+2);
    }
    for(int u=1;u<8;u++)for(int v=1;v<8;v++)for(int w=1;w<8;w++){
      Mask H=F;int mask=u+(v<<3)+(w<<6);
      for(int b=mask;b;b&=b-1)H|=edge(0,__builtin_ctz(b)+1);
      Poly h=hilbert(H),a=hilbert(F);
      ll arr[4];
      for(int x=0;x<4;x++){
        Poly q=h;for(int k=1;k<=5;k++)q[k]+=x*a[k-1];
        assert(q[1]==9+x&&q[5]==0);
        arr[x]=gap(q,q[1]);
      }
      for(int s=1;s<=3;s++)for(int x=3;x>=s;x--)arr[x]-=arr[x-1];
      for(int x=0;x<4;x++){certs++;if(arr[x]<0)negcnt++;}
      tests1++;if(tests1%16==0)pace();
    }
  }
}
int main(int argc,char **argv){
  frac=argc>=2?max(.01,min(.25,atof(argv[1]))):.04;
  init(10);prepare();
  for(int j=0;j<10;j++)stars[j]=vee(j);
  for(int j=0;j<=10;j++){tableC[j][0]=1;for(int i=1;i<=j;i++)tableC[j][i]=tableC[j-1][i]+tableC[j-1][i-1];}
  special();family(0,2,nullptr,0);
  char line[128];
  while(fgets(line,sizeof(line),stdin)){
    line[strcspn(line,"\r\n")]=0;if(!line[0])continue;
    int f=line[0]-63;assert(2<=f&&f<=6);
    int p[6];iota(p,p+f,0);Mask G=0;
    for(int j=1,l=0;j<f;j++)for(int i=0;i<j;i++,l++)if((line[1+l/6]-63)>>(5-l%6)&1){
      G|=edge(i+2,j+2);
      int a=p[i],b=p[j];if(a!=b)for(int t=0;t<f;t++)if(p[t]==a)p[t]=b;
    }
    int nc=0,u=0,comp[6]={};
    for(int i=0;i<f;i++)if(p[i]==i){
      int m=0;
      for(int j=0;j<f;j++)if(p[j]==i){m++;comp[nc]|=3<<(2*j);}
      assert(m>=2);nc++;u+=m/2;
    }
    if(u<=2)family(G,f+2,comp,nc);
  }
  printf("F counts:");for(int i=0;i<=6;i++)printf(" %lld",components[i]);
  printf("\nTemplates of type 1: %lld, type 2: %lld. Finite differences: %lld. Negative: %lld. Direct polynomial checks: %lld. Cache misses: %lld. Q calls: %lld. CPU %.3f wall %.3f\n",tests1,tests2,certs,negcnt,direct,hcalls,nrank,cpu(),wall());
  return negcnt?1:0;
}
