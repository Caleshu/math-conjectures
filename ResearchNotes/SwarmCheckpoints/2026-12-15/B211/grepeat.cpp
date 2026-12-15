// Spectral triple necessary conditions, using connected torus parameterization.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cstring>
#include <numeric>
#include <cassert>
using namespace std;
using U=uint64_t;using I=int32_t;using L=int64_t;
constexpr int D=27,W=2*D;
constexpr U ALL=(U(1)<<53)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
struct Entry{int n,t,e;};struct Block{Entry a[25];int k;};Block block[D];
int up,lo,hi,lim,mode,nspec,spec[D];bool pairmark=false; bool repeated[212][212];
int y[212],x[212][D],C[53][4],card[53];
int old[D][53],col[D][24],nc[D];
long long dupfree,dups,ng;long long countN[D+1],trials,steps,split,rigid,dead,ecount,solves,periods[D+1],tested;
clock_t start;
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(const char *why){
 printf("dupfr=%lld ",dupfree);printf("hits=%lld g=%lld ",dups,ng);printf("%s y3=%d t=%.2f trials=%lld steps=%lld splits=%lld rigid=%lld bad=%lld E=%lld sov=%lld tested=%lld nodes",why,y[3],elapsed(),trials,steps,split,rigid,dead,ecount,solves,tested);
 for(int i=0;i<=up;i++){if(!countN[i])break;printf(" %d:%lld/%lld",i?P[i-1]:1,countN[i],periods[i]);}puts("");fflush(stdout);
}
inline I checked(L a){if(a>100000000||a< -100000000){report("OVERFLOW");abort();}return I(a);}
inline int mod(L a,int m){int z=a%m;return z<0?z+m:z;}
struct Eq{
 int u,v,s,z;
 L dot(const I *c,int n)const{
    L r=0;const int *a=x[u],*b=x[v];
    if(s==2){for(int j=0;j<n;j++)r+=L(a[j]-b[j])*(c[2*j]+c[2*j+1]);}
    else{for(int j=0;j<n;j++)r+=L(a[j]-b[j])*c[2*j+s];}
    return r;
 }
};
struct Model{
 // Coordinates in ker Y basis, constants b/m, each row of a multiplies a free circle parameter.
 int n,r,m,axes;
 I b[W],a[W][W];
 void copy(const Model &z){
    n=z.n;r=z.r;m=z.m;axes=z.axes;memcpy(b,z.b,2*n*sizeof(I));
    for(int j=0;j<r;j++)memcpy(a[j],z.a[j],2*n*sizeof(I));
 }
 void extend(const Model &z){
    copy(z);b[2*n]=b[2*n+1]=0;
    for(int j=0;j<r;j++)a[j][2*n]=a[j][2*n+1]=0;
    memset(a[r],0,2*(n+1)*sizeof(I));memset(a[r+1],0,2*(n+1)*sizeof(I));
    a[r][2*n]=a[r+1][2*n+1]=1;
    ++n;r+=2;
 }
 // -1 free, 0 and 1 stand for 0 and a half, 2 means fixed otherwise.
 int value(Eq e)const{
    for(int j=r-1;j>=0;j--)if(e.dot(a[j],n))return -1;
    int t=mod(e.dot(b,n),m);return !t?0:(2*t==m?1:2);
 }
 void addrow(int u,int v,L z){
    for(int k=0;k<2*n;k++)a[u][k]=checked(a[u][k]-z*a[v][k]);
 }
 void swaprow(int u,int v){
   for(int k=0;k<2*n;k++)swap(a[u][k],a[v][k]);
 }
 // Shorten the integer basis by invertible row subtractions.
 void shorten(){
    if(r<2)return;
    bool large=false;
    for(int j=0;j<r;j++)for(int i=0;i<2*n;i++)if(abs(a[j][i])>=24)large=true;
    if(!large)return;
    bool change;
    do{
      change=false;
      for(int l=0;l<r;l++){
        L norm=0;for(int i=0;i<2*n;i++)norm+=L(a[l][i])*a[l][i];
        if(!norm)continue;
        for(int j=0;j<r;j++)if(j!=l){
           L inner=0;for(int i=0;i<2*n;i++)inner+=L(a[j][i])*a[l][i];
           if(abs(inner)*2<=norm)continue;
           L z=(abs(inner)+norm/2)/norm;
           assert(z<=1000000000);
           addrow(j,l,inner<0?-z:z);change=true;
        }
      }
    }while(change);
 }
 // Recursively impose a list of equations, splitting gcd-th roots as needed.
 template<class F>void solve(const Eq *e,int cnt,int start,F const &cb){
   for(int l=start;l<cnt;l++){
      Eq w=e[l];int z=mod(w.z*(m/2)-w.dot(b,n),m);
      I v[W];int p=-1;
      for(int j=0;j<r;j++){
         v[j]=checked(w.dot(a[j],n));
         if(v[j]&&(p<0||abs(v[j])<=abs(v[p])))p=j;
      }
      if(p<0){if(z)return;continue;}
      if(p!=r-1){swaprow(p,r-1);swap(v[p],v[r-1]);p=r-1;}
      for(int j=0;j<p;j++){
         while(v[j]){
            int q=v[j]/v[p];
            if(q){v[j]-=q*v[p];addrow(j,p,q);}
            if(v[j]){swap(v[j],v[p]);swaprow(j,p);}
         }
      }
      r--;shorten();
      int d=abs(v[p]);
      if(v[p]<0)z=z?m-z:0;
      int den=checked(L(d)*m);
      if(d==1){
         for(int k=0;k<2*n;k++)b[k]=mod(b[k]+L(z)*a[p][k],m);
         continue;
      }
      if(d>10000){report("GCD");abort();}
      for(int j=0;j<d;j++){
         if(j&&d==2&&(z&1)){ng++;continue;}
         Model t;t.copy(*this);t.m=den;int g=den/2;
         for(int k=0;k<2*n;k++){
            t.b[k]=mod(L(b[k])*d+L(z+j*m)*a[p][k],den);
            g=gcd(g,t.b[k]);
         }
         if(g>1){t.m/=g;for(int k=0;k<2*n;k++)t.b[k]/=g;}
         t.solve(e,cnt,l+1,cb);
      }
      return;
   }
   cb(*this);
 }
};
inline bool acceptableE(int ex,const Model &b){
 if(ex<0||card[ex]<2)return true;
 int possible=7;bool covered=true;int *r=C[ex];
 for(int j=1;j<card[ex];j++)for(int k=0;k<j;k++){
    bool can=false;
    for(int a=0;a<3;a++){
       Eq e{r[j],r[k],a,1};int t=b.value(e);
       if(j==1&&pairmark&&t==1)return false;
       if(t==1||t<0)can=true;
       if(t==0||t==1)possible&=~(1<<a);
    }
    covered&=can;
 }
 return covered||possible;
}
inline U rot(U x,int k){return ((x>>k)|(x<<(53-k)))&ALL;}
void dfs(int i,const Model &b,int ex,U full);
struct Option{Eq eq[5];int n,axis;};
struct Options{
 int u[4][4][3];int *r,n;const Model *b;
 int val(int i,int j,int s){
    int &v=u[i][j][s];if(v!=9)return v;
    return u[j][i][s]=v=b->value({r[i],r[j],s,0});
 }
 int prepare(const Model &a,int c,Option *o){
   b=&a;r=C[c];n=card[c];int k=0;
   for(int i=0;i<n;i++)for(int j=0;j<i;j++)for(int s=0;s<3;s++)u[i][j][s]=u[j][i][s]=9;
   int ns=min(3,b->axes+1);
   if(n==2){
      for(int s=0;s<ns;s++){
         int w=val(0,1,s);if(w==1)return -1;
         if(w<0){o[k].axis=s;o[k].n=1;o[k].eq[0]={r[0],r[1],s,1};k++;}
      }
      return k;
   }
   int fix=-1,num=-1;
   for(int l=0;l<3;l++){
      int i=l,j=(l+1)%3;
      int x=val(i,j,0);if(x==-1||x==2)continue;
      int y=val(i,j,1);if(y==-1||y==2)continue;
      if(!x&&!y)return 0;
      fix=!x?0:!y?1:2;num=n==3?l:l==0?0:l==1?2:1;
      ns=max(ns,fix+1);break;
   }
   for(int s=0;s<ns;s++)for(int j=0;j<3;j++){
      if(fix>=0&&(fix!=s||num!=j))continue;
      int i=n==3?j:0,l=n==3?(j+1)%3:1+j,d=n==3?(j+2)%3:1+(j+1)%3,e=1+(j+2)%3;
      int t=(s+1)%3;auto &q=o[k];q.n=0;q.axis=s;
      auto test=[&](int h,int f,int a,int z) {
         int w=val(h,f,a);
         if(w>=0)return w==z;
         q.eq[q.n++]={r[h],r[f],a,z};return true;
      };
      if(!test(i,l,s,0)||!test(i,l,t,1)||!test(i,d,s,1))continue;
      if(n==4&&(!test(d,e,s,0)||!test(d,e,t,1)))continue;
      if(!q.n)return -1;
      k++;
   }
   return k;
 }
};
void advance(int i,int j,const Model& b,int ex,U full){
 while(j<nc[i]){
    int c=col[i][j];
    if(c==ex){++j;continue;}
    if((++steps&524287)==0&&elapsed()>lim){report("LIMIT");exit(2);}
    Option opts[9];Options opt;int n=opt.prepare(b,c,opts);
    if(n<0){++rigid;++j;continue;}
    if(ex<0&&card[c]<4&&mode!=1&&(card[c]!=2||!repeated[C[c][0]][C[c][1]])){
       pairmark=card[c]==2&&mode==0;
       if(mode==2||acceptableE(c,b)){
          ecount++;advance(i,j+1,b,c,full);
       }
       pairmark=false;
    }
    if(!n){dead++;return;}
    for(int k=0;k<n;k++){
       auto &w=opts[k];Model t;t.copy(b);t.axes=card[c]>=3?3:max(t.axes,w.axis+1);++solves;
       t.solve(w.eq,w.n,0,[&](const Model &u){
          split++;advance(i,j+1,u,ex,full);
       });
    }
    return;
 }
 if(mode==2||acceptableE(ex,b))dfs(i+1,b,ex,full);
}

using Q=uint16_t;
Q available[65536],displace[16][65536];
int plus4(int a,int b){return ((a+b)&3)|(((a&12)+(b&12))&12);}
int inv4(int a){return ((-a)&3)|((-(a&12))&12);}
void initgrid(){
   int ok[16]{};
   for(int i=0;i<16;i++)for(int j=0;j<16;j++){
       int z=plus4(i,inv4(j)),x=z&3,y=z>>2;
       if(x==2||y==2||((x+y)&3)==2)ok[i]|=1<<j;
   }
   for(int a=0;a<16;a++)for(int b=a+1;b<16;b++)if(ok[a]>>b&1)
    for(int c=b+1;c<16;c++)if((ok[a]&ok[b])>>c&1)
     for(int d=c+1;d<16;d++)if((ok[a]&ok[b]&ok[c])>>d&1){
      int w=(1<<a)|(1<<b)|(1<<c)|(1<<d);
      for(int k=w;;k=(k-1)&w){available[k]|=w^k;if(!k)break;}
     }
   for(int i=0;i<16;i++)for(int j=1;j<65536;j++){
      int v=__builtin_ctz(j);displace[i][j]=displace[i][j&(j-1)]|(1<<plus4(v,inv4(i)));
   }
}
struct Grid{
 int w[212],s[53],cor[53];Q av[53];
 void init(int i,const Model &b,int ex){
    assert(!b.r&&4%b.m==0);
    memset(s,0,sizeof(s));s[0]=1;w[1]=0;
    for(int k=0;k<i;k++){
       int a=b.b[2*k]*(4/b.m),d=b.b[2*k+1]*(4/b.m),p=P[k];
       if(!k)for(int j=0;j<53;j++)cor[j]=((j*a)&3)|((j*d&3)<<2);
       w[p]=k?plus4(a+4*d,cor[y[p]]):a+4*d;
       for(int j=0;j<block[k].k;j++){
          int n=block[k].a[j].n;
          if(n>p)w[n]=plus4(w[p],w[n/p]);
          s[y[n]]|=1<<w[n];
       }
    }
    for(int j=0;j<53;j++)av[j]=j==ex?65535:available[s[j]];
 }
 int filter(int i,int v,int ex){
   int valid=65535,flex=0;U seen=0;auto &B=block[i];
   for(int j=0;j<B.k;j++){
       auto [n,t,e]=B.a[j];if(e!=1)continue;
       int c=y[t]+v;if(c>=53)c-=53;
       if(!card[c]||c==ex)continue;
       int a=displace[w[t]][av[c]];
       if(ex<0&&card[c]<3){
          if(seen>>c&1)continue;
          seen|=U(1)<<c;
          flex=(flex&a)|valid;
       }else flex&=a;
       valid&=a;if(!(valid|flex))break;
   }
   return valid|flex;
 }
};

struct CacheItem{U head,row;};
CacheItem saved[7][65536];
int perm4[12][16];
void initperm(){
 int p[3]={0,1,2},k=0;
 do{for(int s:{1,3}){
    for(int j=0;j<16;j++){
       int a[3]={j&3,j>>2,(40-(j&3)-(j>>2))&3};
       perm4[k][j]=(s*a[p[0]]&3)|((s*a[p[1]]&3)<<2);
    }
    ++k;
 }}while(next_permutation(p,p+3));
 assert(k==12);
}
bool cachehit(int i,const Model& b,int ex){
 U h=ex+2+64*pairmark;
 for(int j=0;j<i;j++)h=h*64+y[P[j]];
 U row=~U(0);int codes[9];
 for(int j=0;j<i;j++)codes[j]=(b.b[2*j]+4*b.b[2*j+1])*(4/b.m);
 for(int s=0;s<12;s++){
    U u=0;
    for(int j=0;j<i;j++)u=(u<<4)|perm4[s][codes[j]];
    row=min(row,u);
 }
 U k=(h*0x9e3779b97f4a7c15ull+row*0x2545f4914f6cdd1dull)>>48;
 auto &p=saved[i-3][k];if(p.head==h&&p.row==row){dups++;return true;}
 p={h,row};return false;
}
struct RawItem {U h;U code;int8_t coef[36];};
RawItem raw[6][32768];
bool freehit(int i,const Model &b,int ex){
    U h=(ex+2+64*pairmark)*4+b.r;
    for(int j=0;j<i;j++)h=h*64+y[P[j]];
    int8_t buf[36];
    int l=2*i*b.r;
    for(int j=0;j<b.r;j++)for(int t=0;t<2*i;t++){
       int a=b.a[j][t];if(abs(a)>120)return false;
       buf[j*2*i+t]=a;
    }
    U code=0;int trans=0;
    if(b.r==1){
       for(int t=0;t<2*i;t++)if(abs(buf[t])==1){
          if(buf[t]==-1)for(int j=0;j<2*i;j++)buf[j]*=-1;
          trans=b.b[t];break;
       }
    }
    for(int j=0;j<2*i;j++)code=code*4+(((b.b[j]-buf[j]*trans)*(4/b.m))&3);
    U k=h*0x9e3779b97f4a7c15ull+code*0x2545f4914f6cdd1dull;
    for(int t=0;t<l;t++)k=(k+buf[t])*0x100000001b3ull;
    auto &s=raw[i-3][k>>49];
    if(s.h==h&&s.code==code&&!memcmp(s.coef,buf,l)){dupfree++;return true;}
    s.h=h;s.code=code;memcpy(s.coef,buf,l);return false;
}
void dfs(int i,const Model& b,int ex,U full){
 if(i>=3&&i<=8&&b.r>=1&&b.r<=2&&4%b.m==0&&freehit(i,b,ex))return;
 if(i>=3&&i<=9&&!b.r&&4%b.m==0&&cachehit(i,b,ex))return;
 ++countN[i];periods[i]+=b.r==0;
 if(i==up){
    if(countN[i]<=2){
       printf("candidate E=%d ",ex);for(int k=0;k<up;k++)printf("%d ",y[P[k]]);puts("");fflush(stdout);
       if(up==D){
          printf("mod %d free %d values",b.m,b.r);for(int k=0;k<2*i;k++)printf(" %d",b.b[k]);puts("");
          for(int j=0;j<b.r;j++){printf("param");for(int k=0;k<2*i;k++)printf(" %d",b.a[j][k]);puts("");}
          report("FOUND");exit(0);}
    }
    return;
 }
 auto &B=block[i];U choices=!i?2:i==1?((U(1)<<hi)-(U(1)<<lo)):ALL;
 if(i>=7&&211/P[i]==211/P[i-1])choices&=ALL<<y[P[i-1]];
 if(i<nspec)choices&=U(1)<<spec[i];
 U taken=full;if(ex>=0&&card[ex]>=3)taken|=U(1)<<ex;
 for(int k=0;k<B.k&&choices;k++)if(B.a[k].e==1)choices&=~rot(taken,y[B.a[k].t]);
 Grid grid;
 bool fast=i>=3&&!b.r&&4%b.m==0;
 if(fast&&choices)grid.init(i,b,ex);
 while(choices){
    if((++trials&262143)==0&&elapsed()>lim){report("LIMIT");exit(2);}
    int v=__builtin_ctzll(choices);choices&=choices-1;
    unsigned valid=fast?grid.filter(i,v,ex):65535;if(!valid){tested++;continue;}
    int j=0;U nf=full,inter=0;
    for(;j<B.k;j++){
       auto [n,t,e]=B.a[j];int z=y[t]+e*v;y[n]=z%53;x[n][0]=x[t][0]+z/53;
       int c=y[n];if(card[c]>=4-(c==ex))break;
       if(!(inter&(U(1)<<c)))old[i][c]=card[c];
       C[c][card[c]++]=n;
       if(card[c]==4)nf|=U(1)<<c;
       inter|=U(1)<<c;
    }
    if(j==B.k){
       nc[i]=0;
       for(int m=4;m>=2;m--)for(int l=m-1;l>=0;l--)for(U a=inter;a;a&=a-1){
         int c=__builtin_ctzll(a);
         if(card[c]==m&&old[i][c]==l)col[i][nc[i]++]=c;
       }
       if(fast&&__builtin_popcount(valid)<4){
          Model t;t.copy(b);
          t.axes=3;t.r=0;t.m=4;t.n=i+1;
          for(int k=0;k<2*i;k++)t.b[k]=b.b[k]*(4/b.m);
          while(valid){
             int z=plus4(__builtin_ctz(valid),inv4(grid.cor[v]));valid&=valid-1;
             t.b[2*i]=z&3;t.b[2*i+1]=z>>2;
             advance(i,0,t,ex,nf);
          }
       }else{Model t;t.extend(b);advance(i,0,t,ex,nf);}
    }
    while(j)--card[y[B.a[--j].n]];
    if(i==1)report("COMPLETE_PREFIX");
 }
}
int main(int argc,char **argv){
 if(argc<6||argc>33)return 1;
 nspec=argc-6;for(int j=0;j<nspec;j++)spec[j]=atoi(argv[6+j]);
 lo=atoi(argv[1]);hi=atoi(argv[2]);up=atoi(argv[3]);lim=atoi(argv[4]);mode=atoi(argv[5]);
 assert(lo>=0&&hi<=53&&lo<hi&&up<=D);
 for(int n=2;n<=211;n++){
   int i=D-1;while(i>=0&&n%P[i])i--;if(i<0)continue;
   int t=n,e=0;while(t%P[i]==0){t/=P[i];e++;}
   auto &b=block[i];assert(b.k<24);b.a[b.k++]={n,t,e};
   memcpy(x[n],x[t],sizeof(x[n]));if(i)x[n][i]=e;
 }
 for(int a=1;a<=211;a++)for(int b=1;b<=211;b++)
    repeated[a][b]=(max(a,b)/gcd(a,b)<=105);
 initgrid();initperm();card[0]=1;C[0][0]=1;Model b{};b.m=2;start=clock();dfs(0,b,-1,0);report("DONE");
}
