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
template<bool klein> struct Layers{
 bool canonical[212][212]{};
 int h[M]{},neg[M],sum[M][M],R,first,pr,lo,hi,seconds;
 vector<int> Q,block[27],prev[27][8];
 Set allowed[8],A[8]; int word[64],tail[64];
 clock_t started;
 uint64_t count[28]{},step[28]{},numVisited=0;
 inline int plus(int a,int b)const{return sum[a][b];}
 static constexpr int addr(int x,int y){return klein?(x^y):((x+y)&3);}
 static constexpr int subr(int x,int y){return klein?(x^y):((x-y)&3);}
 inline Set shift(const Set &f,int w) const {
   int r=w/L, s=w%L;Set ans{};
   for(int i=0;i<4;i++){U src=f.a[subr(i,r)];ans.a[i]=((src<<s)&ALL)|(src>>(L-s));}
   return ans;
 }
 double elapsed(){return double(clock()-started)/CLOCKS_PER_SEC;}
 void report(int x){
    printf("p%d %c w%d=%d second=%d time=%.2f ",pr,klein?'V':'C',Q[0],first,x,elapsed());
    for(int i=0;i<=int(Q.size());i++){if(!step[i]&&!count[i])break;printf("%d:%llu/%llu ",i==int(Q.size())?107:Q[i],(unsigned long long)count[i],(unsigned long long)step[i]);}puts("");fflush(stdout);
 }
 bool extend(const int t,const int maxlen){
    if(t==maxlen)return true;
    Set choices=allowed[1];
    int val=0;
    for(int k=2;k<=R&&k<=t+1;k++){
       val=plus(val,word[t+1-k]);choices=choices&shift(allowed[k],neg[val]);if(choices.empty())return false;
    }
    if(t==2)choices.del(word[0]);
    while(!choices.empty()){word[t]=choices.take();if(extend(t+1,maxlen))return true;}
    return false;
 }
 bool feasible(int maxlen){
   Set a=allowed[1];
   while(!a.empty()){
      int x=a.take();Set b=a&shift(allowed[2],neg[x]);
      if(b.empty())continue;
      if(R==2)return true;
      while(!b.empty()){
         int y=b.take();
         word[0]=x;word[1]=y;
         if(extend(2,maxlen))return true;
         word[0]=y;word[1]=x;
         if(extend(2,maxlen))return true;
      }
   }
   return false;
 }
 inline bool prepare(int i, const Set& f){
   // The p-free products encountered so far are ordered by largest prime.
   Set t=f;
   auto &v=prev[i][1];
   int idx=1;
   for(int j=R;j>=1;j--){
      for(;idx<(int)prev[i][j].size();idx++){
         t=t&shift(f,neg[h[v[idx]]]);
         if(t.empty())return false;
      }
      allowed[j]=t;
   }
   if(t.count()<2)return false;
   return feasible(i<4?3:(i==4?5:(i==5?6:R+1)));
 }
 void dfs(int i,const Set& f){
   ++step[i];
   if(i>=3&&!prepare(i,f))return;
   ++count[i];
   if(i==int(Q.size())){
     report(h[Q[1]]);
     puts("PREFIX TO SINGLETONS");
     for(int q:Q)printf("%d:%d ",q,h[q]);puts("");
     for(int j=1;j<=R;j++)printf("L%d=%d ",j,allowed[j].count());puts("");
     exit(3);
   }
   int q=Q[i];
   Set a=f;
   if(i==0){a={};a.add(first);}
   if(q>=11){
     for(int n:block[i])if(n!=q&&n!=q*q){
        a=a&shift(f,neg[h[n/q]]);if(a.empty())return;
     }
     if(i&&N/q==N/Q[i-1]){
        int x=h[Q[i-1]];for(int j=0;j<x/L;j++)a.a[j]=0;
        a.a[x/L]&=~((U(2)<<(x%L))-1);
     }
   }
   while(!a.empty()){
      int x=a.take();
      if(i==1){if(x<lo||x>=hi)continue;if(x%32==0)report(x);}
      if(i==2&&!canonical[h[Q[1]]][x])continue;
      if((++numVisited&1048575)==0&&elapsed()>seconds){report(h[Q[1]]);exit(2);}
      Set g=f;bool ok=true;
      for(int n:block[i]){
         int v=plus(x,h[n/q]);
         if(!g.has(v)){ok=false;break;}
         h[n]=v;g.del(v);
      }
      if(ok)dfs(i+1,g);
   }
 }
 void run(int p,int row,int a,int b,int secs){
   started=clock();pr=p;lo=a;hi=b;seconds=secs;
   for(int x=0;x<M;x++){
     neg[x]=subr(0,x/L)*L+(L-x%L)%L;
     for(int y=0;y<M;y++)sum[x][y]=addr(x/L,y/L)*L+(x%L+y%L)%L;
   }
   for(int q:P)if(q!=pr&&q<=105)Q.push_back(q);
   R=0;for(int m=N;m>=pr;m/=pr)R++;
   first=row*L+1;
   int perm[]={0,1,2,3};
   memset(canonical,true,sizeof(canonical));
   do{
      if(perm[row]!=row)continue;
      bool good=true;
      for(int i=0;i<4;i++)for(int j=0;j<4;j++)if(perm[addr(i,j)]!=addr(perm[i],perm[j]))good=false;
      if(good)for(int i=0;i<212;i++)for(int j=0;j<212;j++)
         if(perm[i/L]<i/L||(perm[i/L]==i/L&&perm[j/L]<j/L))canonical[i][j]=false;
   }while(next_permutation(perm+1,perm+4));
   for(int n=1;n<=N;n++)if(n%pr!=0){
      int k=-1;
      for(int i=0;i<(int)Q.size();i++)if(n%Q[i]==0)k=i;
      if(k==-1&&n!=1)continue;
      if(k>=0)block[k].push_back(n);
      for(int i=k+1;i<=(int)Q.size();i++){
          int m=N;
          for(int j=0;j<=R;j++,m/=pr)if(n<=m)prev[i][j].push_back(n);
      }
   }
   Set f{{ALL-1,ALL,ALL,ALL}};dfs(0,f);report(hi);
 }
};
int main(int argc,char**argv){
 if(argc!=7)return 1;
 int p=atoi(argv[2]),row=atoi(argv[3]),a=atoi(argv[4]),b=atoi(argv[5]),secs=atoi(argv[6]);
 if(argv[1][0]=='V'){static Layers<true>r;r.run(p,row,a,b,secs);}
 else{static Layers<false>r;r.run(p,row,a,b,secs);}
}
