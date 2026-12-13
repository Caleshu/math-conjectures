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
using V=int32_t;
struct Basis{
  V a[27][27];int val[27];unsigned set;
  void copy(const Basis &src,int k){
     set=src.set;
     for(unsigned t=set;t;t&=t-1){
        int j=__builtin_ctz(t);
        memcpy(a[j],src.a[j],(j+1)*sizeof(V));val[j]=src.val[j];
     }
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
inline bool insert(Basis &bs,int n,int m,int k,int z){
   V x[27];for(int j=0;j<k;j++)x[j]=vec[n][j]-vec[m][j];
   for(int j=k-1;j>=0;j--){
      if(!x[j])continue;
      if(!(bs.set&(1u<<j))){
         bs.set|=1u<<j;memcpy(bs.a[j],x,(j+1)*sizeof(V));bs.val[j]=z;return true;
      }
      auto y=bs.a[j];
      while(x[j]){
         int64_t q=x[j]/y[j];
         if(q&1)z^=bs.val[j];
         for(int l=0;l<=j;l++){
            int64_t b=x[l]-q*y[l];
            if(b>10000000||b< -10000000){++uncertain;return true;}
            x[l]=b;
         }
         if(x[j]){for(int l=0;l<=j;l++)swap(x[l],y[l]);swap(z,bs.val[j]);}
      }
   }
   return z==0;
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
   if(countall[stopat]>3)return;
   report(h[3]);puts("REACHED");for(int j=0;j<stopat;j++)printf("%d:%d ",P[j],h[P[j]]);puts("");fflush(stdout);
}
void dfs(int i,bool odd,bool bit){
   ++countall[i];extra[i]+=odd&&bit;
   if(i==stopat){finish();return;}
   const auto &s=layer[i];int p=P[i];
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
      if((++work&524287)==0&&elapsed()>seconds){report(h[3]);exit(2);}
      ++attempt[i+1];
      auto &t=layer[i+1];t.avail=s.avail;
      memcpy(t.slot,s.slot,sizeof(s.slot));
      t.bas[0].copy(s.bas[0],i);t.bas[1].copy(s.bas[1],i);
      bool ok=true;
      for(int n:block[i]){
         h[n]=sum[x][h[n/p]];
         if(!addOne(t,n,i+1)){ok=false;break;}
      }
      if(ok)dfs(i+1,odd||((x/L)&1),bit||((x/L)&4));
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
 auto &s=layer[0];for(U &x:s.avail.a)x=ALL;addOne(s,1,0);
 attempt[0]=1;dfs(0,false,false);report(hi);
}
