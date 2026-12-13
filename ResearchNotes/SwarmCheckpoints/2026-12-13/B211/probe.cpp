// Partial 53-residue assignments. Full four-cliques impose relations
// on all Fourier modes of a putative four-coloring in each residue.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cassert>
using namespace std;
using B=uint32_t;using U=uint64_t;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr int N=211,C=53;
constexpr U MASK=(1ull<<53)-1;
struct Base {
 B bs[28];int rk;
 bool add(B x){
    while(x){
       int j=__builtin_ctz(x);
       if(!bs[j]){bs[j]=x;rk++;return true;}x^=bs[j];
    }
    return false;
 }
 void intersection(int i,B* gens,int &r) const{
    r=0;
    for(int j=0;j<i;j++)if(!bs[j]){
       B x=1u<<j;for(int k=j-1;k>=0;k--)if(__builtin_parity(bs[k]&x))x|=1u<<k;
       gens[r++]=x;
    }
 }
};
struct State{
 U occupied[5]; // contains columns used at least k times
 unsigned char num[53],m[53][4];
 Base eq;
};
struct Slot{int n,m,e;};
struct Block{Slot s[24];int k;};
Block block[27];
int v0[212],v1[212],w[27],h[212],freq[27][12];
long long cnt[28],ready[28],bad[28],hi[28],pairable[28],evaluated,tries;
int lo,up,last,rkcap,tlimit;
clock_t started;
double elapsed(){return double(clock()-started)/CLOCKS_PER_SEC;}
void report(int j){
  printf("up to=%d second=%d t=%.2f\n",P[last-1],j,elapsed());
  for(int i=0;i<=last;i++){
     if(!cnt[i])continue;
     printf("%d cnt=%lld keep=%lld high=%lld pair=%lld invalid=%lld dims:",i?P[i-1]:1,cnt[i],ready[i],hi[i],pairable[i],bad[i]);
     for(int j=0;j<11;j++)if(freq[i][j])printf(" %d=%d",j,freq[i][j]);
     puts("");
  }
  fflush(stdout);
}
inline int low(int m,B b){return __builtin_parity(v0[m]&b);}
inline int second(int m,B b){int t=__builtin_popcount(v0[m]&b);return ((t>>1)^__builtin_parity(v1[m]&b))&1;}
struct Parity{
   B a[28]{};
   inline bool add(B x){
      while(x>1){
         int j=31-__builtin_clz(x);if(!a[j]){a[j]=x;return true;}x^=a[j];
      }
      return x==0;
   }
};
inline bool eqpair(Parity& p,B b,int i,int j){
   return p.add(((v0[i]^v0[j])<<2)|2u|(second(i,b)^second(j,b)));
}
bool check(int depth,const State& st){
 int nullity=depth-st.eq.rk;
 if(nullity>rkcap||!st.occupied[4])return true;
 if(nullity==0)return false;
 // Necessary spectral screening, allowing all large powers of two.
 B gens[28];int r;st.eq.intersection(depth,gens,r);
 int no[256];no[0]=-2;
 B b=0;
 for(int t=1;t<(1<<r);t++){
     b^=gens[__builtin_ctz(t)];
     Parity sys{};bool four=true,two=true;int defect=-1;
     for(U a=st.occupied[4];a&&(four||two);a&=a-1){
         const auto &m=st.m[__builtin_ctzll(a)];
         int y=low(m[0],b);int i=low(m[1],b)==y?1:low(m[2],b)==y?2:3;
         int j=i==1?2:1,k=6-i-j;
         if(low(m[j],b)==y)two=false;
         else if(four&&(!eqpair(sys,b,m[0],m[i])||!eqpair(sys,b,m[j],m[k])))four=false;
     }
     if(four){
         // Allow one exceptional column among triples. Drop its forced relation.
         U z=st.occupied[3]&~st.occupied[4];
         int x[53],y[53],n=0;
         for(;z;z&=z-1){
           const auto &m=st.m[__builtin_ctzll(z)];
           int k=low(m[0],b),l=low(m[1],b),q=low(m[2],b);
           if(k==l&&k==q)continue;
           x[n]=k==l?m[0]:m[2];y[n]=k==l?m[1]:k==q?m[0]:m[1];n++;
         }
         for(int drop=0;drop<=n;drop++){
           Parity p=sys;bool ok=true;
           for(int j=0;j<n;j++)if(j!=drop&&!eqpair(p,b,x[j],y[j])){ok=false;break;}
           if(ok){hi[depth]++;return true;}
         }
     }
     for(U z=st.occupied[3]&~st.occupied[4];two&&z;z&=z-1){
         int j=__builtin_ctzll(z);auto &m=st.m[j];
         if(low(m[0],b)==low(m[1],b)&&low(m[1],b)==low(m[2],b)){
            if(defect>=0)two=false;defect=j;
         }
     }
     no[t^(t>>1)]=two?defect:-2;
 }
 for(int i=1;i<(1<<r);i++)if(no[i]>-2)for(int j=i+1;j<(1<<r);j++)if(no[j]>-2&&no[i^j]>-2){
    int d=max(max(no[i],no[j]),no[i^j]);if((no[i]<0||no[i]==d)&&(no[j]<0||no[j]==d)&&(no[i^j]<0||no[i^j]==d)){pairable[depth]++;return true;}
 }
 return false;
}
inline U roll(U z,int k){return ((z>>k)|(z<<(53-k)))&MASK;}
void dfs(int i,const State& st){
   ++cnt[i];
   if((++evaluated&524287)==0&&elapsed()>tlimit){report(w[1]);exit(2);}
   int dim=i-st.eq.rk;if(i<27&&dim<11)freq[i][dim]++;
   if(i>=5&&!check(i,st)){bad[i]++;return;}
   ++ready[i];
   if(i>=last)return;
   U v=MASK;
   if(!i)v=2;
   if(i==1)v=((1ull<<up)-1)&~((1ull<<lo)-1);
   if(i&&N/P[i]==N/P[i-1])v&=MASK<<w[i-1]; // equal columns can have distinct secondary values
   const auto &b=block[i];
   for(int j=0;j<b.k;j++)if(b.s[j].e==1)v&=~roll(st.occupied[4],h[b.s[j].m]);
   while(v){
      int x=__builtin_ctzll(v);v&=v-1;w[i]=x;State g=st;bool ok=true;
      for(int j=0;j<b.k;j++){
         auto [n,m,e]=b.s[j];int a=(h[m]+e*x)%53,c=g.num[a];h[n]=a;
         if(c==4){ok=false;break;}
         g.m[a][c]=n;g.num[a]++;g.occupied[c+1]|=1ull<<a;
         if(c==3){
            auto &u=g.m[a];g.eq.add(v0[u[0]]^v0[u[1]]^v0[u[2]]^v0[n]);
            if(g.eq.rk==i+1&&rkcap>=0){ok=false;break;}
         }
      }
      if(ok)dfs(i+1,g);
   }
}
int main(int argc,char**argv){
 if(argc!=6)return 1;
 lo=atoi(argv[1]);up=atoi(argv[2]);last=atoi(argv[3]);rkcap=atoi(argv[4]);tlimit=atoi(argv[5]);
 if(rkcap>7||last>27||up>53)return 1;
 for(int n=2;n<=N;n++){
   int i=26;while(i>=0&&n%P[i])i--;
   if(i<0)continue;
   int m=n,e=0;while(m%P[i]==0){m/=P[i];e++;}
   auto &b=block[i];b.s[b.k++]={n,m,e};
   v0[n]=v0[m]|((e&1)<<i);v1[n]=v1[m]|(((e>>1)&1)<<i);
 }
 State a{};a.num[0]=1;a.m[0][0]=1;a.occupied[1]=1;
 started=clock();dfs(0,a);report(up);
}
