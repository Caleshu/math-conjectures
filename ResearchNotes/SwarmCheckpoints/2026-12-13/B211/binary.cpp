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
template<bool klein>struct Triple {
 int sum[M][M],neg[M],h[212]{},collected,secs;
 vector<int> block[27],prev[27],labels;
 bool canon[M][M]{};
 Set cols[53];
 long long nodes[28]{},dups[28]{},num=0;
 clock_t started;
 double elapsed(){return double(clock()-started)/CLOCKS_PER_SEC;}
 inline Set shift(const Set& f,int x)const{
   Set g;int r=klein?x/L:((4-x/L)&3),s=x%L;
   for(int j=0;j<4;j++){auto z=f.a[klein?j^r:((j+r)&3)];g.a[j]=((z<<s)&ALL)|(z>>(L-s));}
   return g;
 }
 inline Set single(const Set& f)const{
    Set e;for(int j=0;j<4;j++)e.a[j]=(~f.a[j])&f.a[j^1]&f.a[j^2]&f.a[j^3];return e;
 }
 void report(int m){
   printf("first=%d second=%d t=%.3f ",h[2],m,elapsed());
   for(int i=0;i<28&&nodes[i];i++)printf("%d:%lld/%lld ",P[i],nodes[i],dups[i]);puts("");fflush(stdout);
 }

 // One duplicate y and no other collision: each of y+-delta must be a hole.
 // Along every delta cycle, all ordinary labels represent one equivalence
 // class of correction periods. Test the induced equations on exponent vectors.
 using Vec=array<long long,27>;
 Vec vec[212];vector<int> seen[28];int group[M][8],kind[M];
 long long tests=0,only[8]{};
 bool viable(int i,int u,int k){
    tests++;
    int ref[53]{},a=0,b=0;
    for(int n:seen[i])if(h[n]==u){if(!a)a=n;else b=n;}
    if(!a||!b)abort();
    Vec d{};for(int j=0;j<i;j++)d[j]=vec[a][j]-vec[b][j];
    // Incremental triangular basis of the group of forced periods, plus 2d.
    Vec bas[27];long long active=0;
    auto add=[&](Vec x,bool insert){
      for(int j=i-1;j>=0;j--){
        if(!x[j])continue;
        if(!(active&(1ll<<j))){
           if(!insert)return false;
           active|=1ll<<j;bas[j]=x;return true;
        }
        auto &y=bas[j];
        while(x[j]){
           auto t=x[j]/y[j];
           if(!insert&&x[j]%y[j])return false;
           for(int l=0;l<=j;l++){
              if(__builtin_mul_overflow(t,y[l],&temp)||__builtin_sub_overflow(x[l],temp,&x[l]))return false;
              if(x[l] < -1000000000000000LL||x[l] >1000000000000000LL)return false;
           }
           if(x[j])x.swap(y);
        }
      }
      return true;
    };
    Vec z{};for(int j=0;j<i;j++)z[j]=2*d[j];
    if(!add(z,true))return true;
    for(int n:seen[i])if(h[n]!=u){
       int c=group[h[n]][k];
       if(!ref[c])ref[c]=n;
       else{
          for(int j=0;j<i;j++)z[j]=vec[n][j]-vec[ref[c]][j];
          if(!add(z,true))return true;
       }
    }
    return !add(d,false);
 }
 long long temp;
 int filter(int i,const Set& f,int u,int mask){
    Set choices=shift(f,neg[u]);int poss=0;
    while(!choices.empty()){
       int d=choices.take();
       if(d<neg[d]&&f.has(sum[u][neg[d]]))poss|=1<<kind[d];
    }
    poss&=mask;
    for(int k=0;k<8;k++)if(poss&(1<<k))if(!viable(i,u,k))poss&=~(1<<k);
    return poss;
 }
 void finish(int u,int mask,const Set& free){
   if(u<0)abort();
   Set choices=shift(free,neg[u]);
   while(!choices.empty()){
      int d=choices.take();
      if(d<neg[d]&&free.has(sum[u][neg[d]])&&(mask&(1<<kind[d]))){
         long long c=++only[kind[d]];
         if(c<=8){
            printf("candidate %d d=%d u=%d",kind[d],d,u);
            for(int j=0;j<27;j++)printf(" %d",h[P[j]]);puts("");fflush(stdout);
         }
      }
   }
 }
 void dfs(int i,Set f,int u=-1,int times=255){
    ++nodes[i];dups[i]+=u!=-1;
    if((++num&1048575)==0&&elapsed()>secs){report(h[3]);exit(2);}
    if(u>=0&&(i==9||i==14||i==19||i==23||i==27)){
      times=filter(i,f,u,times);if(!times)return;
    }
    if(i==27){finish(u,times,f);return;}
    int p=P[i];
    Set e{};if(u<0)for(int j=0;j<4;j++)e.a[j]=ALL^f.a[j];
    Set a=f,b=e;
    if(i>=4){
       for(int n:block[i])if(n!=p&&n!=p*p){
          int d=neg[h[n/p]];
          Set ok=shift(f,d),rep=shift(e,d),a1=a&ok,b1=b&ok,b2=a&rep;
          a=a1;for(int j=0;j<4;j++)b.a[j]=b1.a[j]|b2.a[j];
          if(a.empty()&&b.empty())return;
       }
    }
    for(int j=0;j<4;j++)a.a[j]|=b.a[j];
    if(i==0){a={};a.add(collected);}
    if(i>0&&N/p==N/P[i-1]){
       int low=h[P[i-1]];for(int j=0;j<low/L;j++)a.a[j]=0;
       a.a[low/L]&=~((U(2)<<(low%L))-1);
    }
    while(!a.empty()){
       int x=a.take();
       if(i==1&&x%32==0)report(x);
       if(i==2&&!canon[h[3]][x])continue;
       int used=u,nt=times;Set g=f;bool ok=true,repeat=false;
       for(int n:block[i]){
          int y=sum[x][h[n/p]];h[n]=y;
          if(g.has(y)){g.del(y);continue;}
          if(repeat||!e.has(y)){ok=false;break;}
          repeat=true;
          if(used<0){
            used=y;nt=255;
          }else nt++;
       }
       if(ok)dfs(i+1,g,used,nt);
    }
 }
 void run(int row,int limit){
   started=clock();secs=limit;collected=row*L+1;
   for(int x=0;x<M;x++){
     neg[x]=(klein?(x/L):((4-x/L)&3))*L+(L-x%L)%L;cols[x%L].add(x);
     for(int y=0;y<M;y++)sum[x][y]=(klein?((x/L)^(y/L)):((x/L+y/L)&3))*L+(x%L+y%L)%L;
   }
   int r[]={0,1,2,3};memset(canon,true,sizeof(canon));
   do{
     if(r[row]!=row||(!klein&&r[2]!=2))continue;
     for(int i=0;i<M;i++)for(int j=0;j<M;j++)if(r[i/L]<i/L||(r[i/L]==i/L&&r[j/L]<j/L))canon[i][j]=false;
   }while(next_permutation(r+1,r+4));
   labels.push_back(1);
   for(int n=2;n<=N;n++){
      int j=np-1;while(n%P[j])j--;if(j>=27)continue;
      block[j].push_back(n);labels.push_back(n);
   }
   if(labels.size()!=191)abort();
   seen[0].push_back(1);
   for(int i=0;i<27;i++){
     seen[i+1]=seen[i];
     for(int n:block[i]){vec[n]=vec[n/P[i]];vec[n][i]++;seen[i+1].push_back(n);}
   }
   for(int x=0;x<M;x++){
      int r=x/53;
      group[x][0]=0;group[x][1]=r;group[x][2]=x%53;
      group[x][3]=r%2;group[x][4]=r/2;group[x][5]=(r%2)^(r/2);
      if(x%53==0)kind[x]=2;
      else if(!r)kind[x]=1;
      else if(!klein)kind[x]=r==2?3:0;
      else kind[x]=r==1?4:r==2?3:5;
   }
   Set f{{ALL-1,ALL,ALL,ALL}};dfs(0,f);report(M);printf("tests=%lld",tests);for(int i=0;i<8;i++)printf(" %lld",only[i]);puts("");
 }
};
int main(int argc,char**argv){
 if(argc!=4)return 1;
 if(argv[3][0]=='V'){static Triple<true> s;s.run(atoi(argv[1]),atoi(argv[2]));}
 else{static Triple<false>s;s.run(atoi(argv[1]),atoi(argv[2]));}
}
