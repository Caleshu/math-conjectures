// Prime-weight search for the length 211 cascade in a group of order 212.
// Element 53*r+s represents (r,s) in H x Z_53. H is Z_4 or F_2^2.
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cassert>
#include <vector>
#include <algorithm>
using namespace std;
using U = uint64_t;
constexpr int N = 211, M = 424, L=53;
constexpr U ALL = (U(1)<<L)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int np = sizeof(P)/sizeof(P[0]);
constexpr int B[]={0,0,0,0,0,0,12,11,9,7,6,5,5,4,4,3,3,3,3,2,2,2,2,2,2,2,2};
struct Set {
 U a[8];
 inline bool has(int x) const {return (a[x/L]>>(x%L))&1;}
 inline void add(int x) {a[x/L]|=U(1)<<(x%L);}
 inline void del(int x) {a[x/L]&=~(U(1)<<(x%L));}
 inline bool empty() const {U x=0;for(int j=0;j<8;j++)x|=a[j];return x==0;}
 inline Set operator&(const Set& b) const {Set r;for(int j=0;j<8;j++)r.a[j]=a[j]&b.a[j];return r;}
 inline int take() {for(int r=0;r<8;r++)if(a[r]) {int s=__builtin_ctzll(a[r]);a[r]&=a[r]-1;return r*L+s;}return -1;}
};

#include <cstring>
// Two binary functions, carried by arbitrary dyadic phases.
// a in Z4 and b in Z2 are the lowest digits of the two phases.
// A signed lattice of differences, reduced 2-adically.
// Each stored row has a distinct highest-index pivot of minimum
// 2-adic valuation, so its primitive part is independent mod 2.
struct Row{
 U a[27];
 int z,sh;
};
Row arena[32000];int top;
U allowed[3][64][2][4];
struct Basis{
 unsigned short place[27]; U mask;int axis;
 void copy(const Basis&b,int k){
   memcpy(place,b.place,k*sizeof(unsigned short));mask=b.mask;axis=b.axis;
   if(k<27)place[k]=0;
 }
};
struct Cell{unsigned char n,p[4];};
struct State {Set avail;Cell slot[53];Basis bas[2];};
int h[212],neg[M],sum[M][M],vec[212][27],rho[212],ord[212];
vector<int> block[27];
State layer[28];
long long countall[28],attempt[28],extra[28],uncertain=0,work=0;
int row,lo,hi,seconds,stopat;
clock_t start;
inline Set shift(const Set& f,int w){
   int r=w/L,s=w%L;Set ans{};
   for(int j=0;j<8;j++){U z=f.a[(((j-r)&3)|((j^r)&4))];ans.a[j]=((z<<s)&ALL)|(z>>(L-s));}
   return ans;
}
inline int firstPivot(Row &v,int n){
   int s=64,j=-1;
   for(int l=0;l<n;l++)if(v.a[l]){
      int t=__builtin_ctzll(v.a[l]);if(t<=s){j=l;s=t;}
   }
   v.sh=s;return j;
}
inline bool insert(Basis &bs,int n,int m,int k,int z){
   Row x;x.z=z;
   for(int j=0;j<k;j++)x.a[j]=U(vec[n][j]-vec[m][j]);
   for(;;){
      int j=firstPivot(x,k);if(j<0)return !x.z;
      int t=bs.place[j];
      if(!t||arena[t].sh>x.sh){
         int b=bs.axis?1:2;
         U r=0;
         for(int i=0;i<k;i++){
            int v=h[P[i]]/L;
            r+=(x.a[i]>>x.sh)*(bs.axis?v>>2:v&3);
         }
         if(x.sh>57){++uncertain;return true;}
         bs.mask&=allowed[b][x.sh][x.z][r&((1<<b)-1)];
         if(!bs.mask)return false;
         U q=x.a[j]>>x.sh,y=1;
         if(q!=1){y=(3*q)^2;for(int i=0;i<4;i++)y*=2-q*y;}
         for(int i=0;i<k;i++)x.a[i]*=y;
         if(++top>=32000)abort();
         bs.place[j]=top;arena[top].z=x.z;arena[top].sh=x.sh;memcpy(arena[top].a,x.a,k*sizeof(U));memset(arena[top].a+k,0,(27-k)*sizeof(U));
         if(!t)return true;
         x.sh=arena[t].sh;x.z=arena[t].z;memcpy(x.a,arena[t].a,k*sizeof(U));t=top;
      }
      auto &v=arena[t];U d=x.a[j]>>v.sh;
      if(d&1)x.z^=v.z;
      for(int i=0;i<k;i++)x.a[i]-=d*v.a[i];
   }
}
bool coprime[212][212];struct Pair{int n,m;};
Pair flex[318];int nf;
bool checkOptions(int i,Basis A,Basis B,int j,bool solve){
   for(;j<nf;j++){
      auto [n,m]=flex[j];int keep=top;
      Basis x=A,y=B;
      bool a=insert(x,n,m,i,1);
      if(a&&top==keep)continue;
      int mid=top;bool b=insert(y,n,m,i,1);
      if(!a&&!b)return false;
      if(b&&top==mid){top=keep;continue;}
      if(!a){B=y;continue;}
      if(!b){A=x;top=mid;continue;}
      if(!solve){top=keep;continue;}
      int now=top;
      if(checkOptions(i,x,B,j+1,true))return true;
      top=now;return checkOptions(i,A,y,j+1,true);
   }
   return true;
}
bool prune(State &s,int i,bool exact){
   nf=0;
   for(const auto&a:s.slot)for(int l=1;l<a.n;l++)for(int j=0;j<l;j++){
      int n=a.p[l],m=a.p[j];if(h[n]!=h[m])continue;
      // only primitive representatives needed
      if(!coprime[n][m])continue;
      flex[nf++]={n,m};
   }
   int keep=top;
   bool ok=checkOptions(i,s.bas[0],s.bas[1],0,exact);
   top=keep;return !ok;
}
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(int m){
  printf("r2=%d w3=%d t=%.2f skipped=%lld ",row,m,elapsed(),uncertain);
  for(int i=0;i<28&&attempt[i];i++)printf("%d:%lld/%lld[%lld] ",P[i],countall[i],attempt[i],extra[i]);
  puts("");fflush(stdout);
}

// With distinct low digits at most two groups of size at most two
// can occur at a column, since all cross-edges flip the same bit.
inline bool addOne(State &s,int n,int depth){
   const int x=h[n],r=x/L,c=x%L;auto &a=s.slot[c];
   if(!s.avail.has(x))return false;
   if(!a.n){
      for(int k=0;k<8;k++)if(((k^r)&3)&&((k^r)&4))s.avail.del(c+L*k);
      a.p[0]=n;a.n=1;return true;
   }
   int other=-1,nd=0,ns=0;
   for(int i=0;i<a.n;i++){
      int u=h[a.p[i]]/L;
      if(u!=r){other=u;nd++;}else ns++;
   }
   if(other!=-1){
      if(nd>2||ns>=2)return false;
      int flip=((other^r)&3)?1:0;
      if(((other^r)&3)&&((other^r)&4))abort();
      // Add cross and within equations on all pairs if a group has just split.
      if(!ns&&nd==2&&!insert(s.bas[1-flip],a.p[0],a.p[1],depth,1))return false;
      for(int j=0;j<a.n;j++){
         int m=a.p[j],q=h[m]/L;
         if(q!=r&&q!=other)abort();
         if(!insert(s.bas[q!=r?flip:1-flip],n,m,depth,1))return false;
      }
      for(int k=0;k<8;k++)if((k!=other||nd==2)&&(k!=r||ns==1))s.avail.del(c+L*k);
   }else if(a.n>=2){
      for(int k=0;k<8;k++)if(k!=r||a.n==3)s.avail.del(c+L*k);
   }
   if(a.n>=4)abort();
   a.p[a.n++]=n;
   return true;
}
void finish(){

   report(h[3]);puts("REACHED");for(int j=0;j<stopat;j++)printf("%d:%d ",P[j],h[P[j]]);puts("");fflush(stdout);
}
void dfs(int i,bool odd,bool bit){
   ++countall[i];extra[i]+=odd&&bit;
   auto &s=layer[i];
   if(i>=3&&prune(s,i,i<=7||i==stopat||i==10||i==14||i==19))return;
   if(i==stopat){finish();exit(3);}
   int p=P[i];
   Set a=s.avail;
   if(i==0){a={};a.add(53*row+1);}
   if(i>=4){
      for(int n:block[i])if(n!=p&&n!=p*p){
         a=a&shift(s.avail,neg[h[n/p]]);if(a.empty())return;
      }
   }
   if(i&&N/P[i-1]==N/p){
      int low=h[P[i-1]];for(int j=0;j<low/L;j++)a.a[j]=0;
      a.a[low/L]&=~((U(1)<<(low%L))-1);
   }
   if(!odd){a.a[3]=a.a[7]=0;}
   if(i==5){
      for(int k=0;k<8;k++)if((!odd&&!(k&1))||(!bit&&!(k&4)))a.a[k]=0;
   }
   while(!a.empty()){
      int x=a.take();
      if(i==1&&(x<lo||x>=hi))continue;
      if((++work&65535)==0&&elapsed()>seconds){report(h[3]);exit(2);}
      ++attempt[i+1];
      int keep=top;
      auto &t=layer[i+1];t.avail=s.avail;
      memcpy(t.slot,s.slot,sizeof(s.slot));
      t.bas[0].copy(s.bas[0],i);t.bas[1].copy(s.bas[1],i);
      bool ok=true;
      for(int n:block[i]){
         h[n]=sum[x][h[n/p]];
         if(!addOne(t,n,i+1)){ok=false;break;}
      }
      if(ok)dfs(i+1,odd||((x/L)&1),bit||((x/L)&4));
      top=keep;
   }
}
int main(int argc,char**argv){
 if(argc!=6)return 1;
 row=atoi(argv[1]);lo=atoi(argv[2]);hi=atoi(argv[3]);seconds=atoi(argv[4]);stopat=atoi(argv[5]);start=clock();
 for(int x=0;x<M;x++){
   neg[x]=(((4-x/L)&3)|((x/L)&4))*L+(L-x%L)%L;
   for(int y=0;y<M;y++)sum[x][y]=(((x/L+y/L)&3)|((x/L^y/L)&4))*L+(x%L+y%L)%L;
 }
 for(int n=2;n<=N;n++){
   int j=np-1;while(n%P[j])j--;
   if(j>=27)continue;
   block[j].push_back(n);
   memcpy(vec[n],vec[n/P[j]],sizeof(vec[n]));vec[n][j]++;
 }
 for(int n=1;n<=211;n++)for(int m=1;m<=211;m++){int u=n,v=m;while(v){int z=u%v;u=v;v=z;}coprime[n][m]=(u==1);}
 auto &s=layer[0];for(int b=1;b<=2;b++)for(int sh=0;sh<=57;sh++)for(int z=0;z<2;z++)for(int w=0;w<(1<<b);w++){
    U r=0;
    for(int e=b+1;e<60;e++){
       bool valid;
       if(e<=sh)valid=!z;
       else if(e>sh+b)valid=!w;
       else valid=(((1<<(e-sh))-1)&w)==(z<<(e-sh-1));
       if(valid)r|=1ull<<e;
    }
    allowed[b][sh][z][w]=r;
 }
 s.bas[0].axis=0;s.bas[1].axis=1;
 s.bas[0].mask=((1ull<<60)-8);s.bas[1].mask=((1ull<<60)-4);
for(U &x:s.avail.a)x=ALL;addOne(s,1,0);
 attempt[0]=1;dfs(0,false,false);report(hi);
}
