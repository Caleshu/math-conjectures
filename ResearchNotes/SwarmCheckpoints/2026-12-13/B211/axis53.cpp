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
constexpr int N = 211, M = 212, L=53;
constexpr U ALL = (U(1)<<L)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int np = sizeof(P)/sizeof(P[0]);
constexpr int B[]={0,0,0,0,0,0,12,11,9,7,6,5,5,4,4,3,3,3,3,2,2,2,2,2,2,2,2};
struct Set {
 U a[4];
 inline bool has(int x) const {return (a[x/L]>>(x%L))&1;}
 inline void add(int x) {a[x/L]|=U(1)<<(x%L);}
 inline void del(int x) {a[x/L]&=~(U(1)<<(x%L));}
 inline int count() const {return __builtin_popcountll(a[0])+__builtin_popcountll(a[1])+__builtin_popcountll(a[2])+__builtin_popcountll(a[3]);}
 inline bool empty() const {return !(a[0]|a[1]|a[2]|a[3]);}
 inline Set operator&(const Set& b) const {return {{a[0]&b.a[0],a[1]&b.a[1],a[2]&b.a[2],a[3]&b.a[3]}};}
 inline Set operator-(const Set& b) const {return {{a[0]&~b.a[0],a[1]&~b.a[1],a[2]&~b.a[2],a[3]&~b.a[3]}};}
 inline int take() {for(int r=0;r<4;r++)if(a[r]) {int s=__builtin_ctzll(a[r]);a[r]&=a[r]-1;return r*L+s;}return -1;}
};

#include <cstring>
// h: prime weights in Z4 x Z53. Adjustment by one Z4 unit according
// to a binary function, constant or complementary along specified edges.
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
struct Cell{unsigned char n;};
struct State {
    Set avail;unsigned char first[212],equal[4];Basis bas;Set doubled;
};
int h[212],neg[M],sum[M][M],vec[212][27],rho[212],ord[212];
vector<int> block[27];
State layer[28];
long long countall[28],attempt[28],extra[28],uncertain=0,work=0;
int row,lo,hi,seconds,modes[4],klein;
int candidates[212],dcount;
long long leaves=0,passing=0;
inline Set both(Set a,Set b){for(int j=0;j<4;j++)a.a[j]|=b.a[j];return a;}
inline Set allused(const State&s){Set f;for(int j=0;j<4;j++)f.a[j]=(ALL^s.avail.a[j]);return f;}
inline Set dbl(const State&s){return s.doubled;}
inline Set used(const State&s){Set f;for(int j=0;j<4;j++)f.a[j]=modes[j]<0?0:ALL^s.avail.a[j];return f;}
clock_t start;
inline Set shift(const Set& f,int w){
   int r=w/L,s=w%L;Set ans{};
   for(int j=0;j<4;j++){U z=f.a[klein?(j^r):((j-r)&3)];ans.a[j]=((z<<s)&ALL)|(z>>(L-s));}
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

inline bool killedBy2(const Basis&bs,int start){
 V a[27]{};a[start]=2;
 for(int j=start;j>=0;j--){
    if(!a[j])continue;
    if(!(bs.set&(1u<<j))||a[j]%bs.a[j][j])return false;
    int64_t t=a[j]/bs.a[j][j];
    for(int k=0;k<=j;k++){int64_t z=a[k]-t*bs.a[j][k];if(z>10000000||z< -10000000)return false;a[k]=z;}
 }
 // 2*lambda is forced to either zero or one half here; re-evaluate its sign below.
 V x[27]{};x[start]=2;int sign=0;
 for(int j=start;j>=0;j--)if(x[j]){
    int64_t t=x[j]/bs.a[j][j];if(t&1)sign^=bs.val[j];
    for(int k=0;k<=j;k++)x[k]-=t*bs.a[j][k];
 }
 return sign==0;
}
inline bool rigid(const Basis&b){for(int j=0;j<6;j++)if(!killedBy2(b,j))return false;return true;}
inline bool place(State &s,int n,int depth,bool &dup){
    int x=h[n],r=x/L,k=modes[r];
    if(!s.avail.has(x))return false;
    if(s.first[x]){
       if(k!=0)return false;
       if(!insert(s.bas,n,s.first[x],depth,1))return false;
       s.avail.del(x);s.doubled.add(x);dup=true;
    }else{
       if(k){
         if(s.equal[k-1]&&!insert(s.bas,n,s.equal[k-1],depth,0))return false;
         s.equal[k-1]=n;
         s.avail.del(x);
       }
       s.first[x]=n;
    }
    return true;
}
bool testDisplacement(const State& s,int i,int d){
   Basis b;b.copy(s.bas,i);
   Set occ=used(s);
   for(int j=0;j<4;j++)if(!modes[j]){
      U z=0;for(int k=j*L;k<(j+1)*L;k++)if(s.first[k])z|=1ull<<(k%L);
      occ.a[j]=z;
   }
   if(!(s.doubled&shift(occ,d)).empty()||!(s.doubled&shift(occ,neg[d])).empty())return false;
   Set edges=occ&shift(occ,neg[d]);
   while(!edges.empty()){
      int x=edges.take(),y=sum[x][d];
      if(!insert(b,s.first[x],s.first[y],i,0))return false;
   }
   return !rigid(b);
}
unsigned filter(const State&s,int i,unsigned bits){
   if(rigid(s.bas))return 0;
   unsigned p=0;
   while(bits){
      int k=__builtin_ctz(bits);bits&=bits-1;
      if(testDisplacement(s,i,candidates[k]))p|=1u<<k;
   }
   return p;
}
void finish(const State&s,unsigned bits){
   leaves++;
   while(bits){
      int k=__builtin_ctz(bits);bits&=bits-1;
      int d=candidates[k];
      bool seen[M]{};int cap=0;
      for(int z=0;z<M;z++)if(!seen[z]){
         int y=z;while(!seen[y]){seen[y]=true;cap++;y=sum[y][d];}
      }
      if(cap!=212)abort();
      // Only report partial certificates. Extra singleton placements and the final period equations are checked separately.
      passing++;if(passing<=5){printf("CAND d=%d ",d);for(int j=0;j<27;j++)printf("%d ",h[P[j]]);puts("");fflush(stdout);}
   }
}
int allowedrow[7][4096];
void dfs(int i,bool dup,unsigned bits,int prefix=0){
   ++countall[i];extra[i]+=dup;
   const auto &s=layer[i];
   if(i>=6&&rigid(s.bas))return;
   if(i==8||i==10||i==14||i==19||i==23||i==27){bits=filter(s,i,bits);if(!bits)return;}
   if(i==27){finish(s,bits);return;}
   int p=P[i];
   Set a=s.avail;
   if(i==0){a={};a.add(53*row+1);}
   if(i>=4){
      for(int n:block[i])if(n!=p&&n!=p*p){
         a=a&shift(s.avail,neg[h[n/p]]);if(a.empty())return;
      }
   }
   if(i<6){int m=allowedrow[i][prefix];
      for(int j=0;j<4;j++) if(!(m&(1<<j)))a.a[j]=0;
   }
   if(i&&N/P[i-1]==N/p){
      int low=h[P[i-1]];for(int j=0;j<low/L;j++)a.a[j]=0;
      a.a[low/L]&=~((U(1)<<(low%L))-1);
   }
   while(!a.empty()){
      int x=a.take();
      if(i==1){
         if(x<lo||x>=hi)continue;

      }
      if((++work&524287)==0&&elapsed()>seconds){report(h[3]);exit(2);}
      ++attempt[i+1];
      auto &t=layer[i+1];t.avail=s.avail;
      memcpy(t.first,s.first,sizeof(s.first));memcpy(t.equal,s.equal,sizeof(s.equal));t.doubled=s.doubled;t.bas.copy(s.bas,i);
      bool ok=true,dd=dup;
      for(int n:block[i]){
         h[n]=sum[x][h[n/p]];
         if(!place(t,n,i+1,dd)){ok=false;break;}
      }
      if(ok)dfs(i+1,dd,bits,i<6?prefix*4+x/L:0);
   }
}
int main(int argc,char**argv){
 if(argc!=8)return 1;
 klein=argv[1][0]=='V';row=atoi(argv[2]);lo=0;hi=212;seconds=atoi(argv[3]);start=clock();
 for(int j=0;j<4;j++)modes[j]=argv[4][j]=='x'?-1:argv[4][j]-'0';
 int rd=atoi(argv[5]), lim=atoi(argv[6]);for(int j=1;j<=lim;j++)candidates[dcount++]=rd*53+j;
 printf("mode %s r2=%d groups=%s delta=%d limit=%d\n",argv[1],row,argv[4],rd,lim);
 for(const char* str=argv[7];*str;str+=6){
     int v=0;
     for(int i=0;i<6;i++){int j=str[i]-'0';allowedrow[i][v]|=1<<j;v=v*4+j;}
 }
 for(int x=0;x<M;x++){
   neg[x]=(klein?x/L:((4-x/L)&3))*L+(L-x%L)%L;
   for(int y=0;y<M;y++)sum[x][y]=(klein?((x/L)^(y/L)):((x/L+y/L)&3))*L+(x%L+y%L)%L;
 }
 for(int n=2;n<=N;n++){
   int j=np-1;while(n%P[j])j--;
   if(j>=27)continue;
   block[j].push_back(n);
   memcpy(vec[n],vec[n/P[j]],sizeof(vec[n]));vec[n][j]++;
 }
 auto &s=layer[0];for(int j=0;j<4;j++)s.avail.a[j]=modes[j]<0?0:ALL;
 bool dup=false;if(!place(s,1,0,dup))return 0;
 attempt[0]=1;dfs(0,false,(1u<<dcount)-1);report(hi);printf("DONE leaves=%lld passing=%lld\n",leaves,passing);
}
