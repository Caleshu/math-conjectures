// Core projections into finite abelian groups with invariant factors.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <numeric>
#include <ctime>
using namespace std;
constexpr int P[]={2,3,5,7,11,13};
int m,nf,cyc[8],ord[212],h[212]{},u[212]{},gs[100],gn=0;
int add[212][212],neg[212],frac[212];
vector<int> blk[6];
long long visits[7]{},kept[7]{},roots=0,survive=0,countgroups=0,checks=0;
int limit,first,last;
clock_t started;double elapsed(){return (clock()-started)/double(CLOCKS_PER_SEC);}
void describe(const char *message){
 printf("%s m=%d g=",message,m);for(int i=0;i<nf;i++)printf("%d.",cyc[i]);
 printf(" w2=%d t=%.2f groups=%lld roots=%lld count",h[2],elapsed(),countgroups,roots);
 for(int i=0;i<=6;i++)printf(" %lld/%lld",visits[i],kept[i]);puts("");fflush(stdout);
}
bool canon(int x){
 int a=x;
 for(int i=0;i<nf;i++){
    int r=a%cyc[i];if(r&&gcd(r,cyc[i])!=r)return false;
    if(i>0&&cyc[i]==cyc[i-1]&&r<frac[i-1])return false;
    frac[i]=r;a/=cyc[i];
 }
 return true;
}
struct Missing{int a[212],n;};
template<int i>void dfs(const Missing &old){
 ++visits[i];
 if constexpr(i==3)if((++checks&32767)==0&&elapsed()>limit){describe("LIMIT");exit(2);}
 if constexpr(i==6){
    if(m<200||old.n){
       if(++survive<10){describe("EXAMPLE");printf("weights");for(int p:P)printf(" %d",h[p]);if(m>=200)printf(" missing=%d",old.a[0]);puts("");fflush(stdout);}
    }
    return;
 }else{
    int p=P[i];const auto &b=blk[i];
    for(int x=1;x<m;x++){
       if(u[x])continue;
       if constexpr(i==0){if(ord[x]<8||!canon(x))continue;++roots;}
       if constexpr(i==1){if(x>neg[x]&&h[2]==neg[h[2]])continue;}
       int before=gn;
       for(int n:b){
         int y=add[x][h[n/p]];if(u[y])break;
         gs[gn++]=h[n]=y;u[y]=1;
       }
       if(gn-before==int(b.size())){
          ++kept[i+1];
          if constexpr(i<3)dfs<i+1>(old);
          else{
             if(m<200)dfs<i+1>(old);
             else {
                Missing gaps;gaps.n=0;
                if constexpr(i==3){
                   for(int d=1;d<m;d++)if(d<=neg[d]&&!u[d]&&!u[neg[d]]){
                      auto a=add[d];int j=1;
                      while(j<gn&&!u[a[gs[j]]])j++;
                      if(j==gn)gaps.a[gaps.n++]=d;
                   }
                }else{
                   for(int j=0;j<old.n;j++){
                      int d=old.a[j],k=before;auto a=add[d],v=add[neg[d]];
                      while(k<gn&&!u[a[gs[k]]]&&!u[v[gs[k]]])k++;
                      if(k==gn)gaps.a[gaps.n++]=d;
                   }
                }
                if(gaps.n)dfs<i+1>(gaps);
             }
          }
       }
       while(gn>before)u[gs[--gn]]=0;
    }
 }
}
void groups(int k,int low,int rem){
 if(rem>1){
    for(int v=low;v<=rem;v+=low)if(rem%v==0){cyc[k]=v;groups(k+1,v,rem/v);}
    return;
 }
 nf=k;countgroups++;
 for(int a=0;a<m;a++)for(int b=0;b<m;b++){
    int d=1,c=0;
    for(int i=0;i<nf;i++){c+=d*((a/d+b/d)%cyc[i]);d*=cyc[i];}
    add[a][b]=c;if(!c)neg[a]=b;
 }
 for(int a=0;a<m;a++){int b=a;ord[a]=1;while(b){b=add[b][a];ord[a]++;}}
 Missing a{};dfs<0>(a);describe("GROUP");
}
int main(int argc,char**argv){
 if(argc!=4)return 1;
 first=atoi(argv[1]);last=atoi(argv[2]);limit=atoi(argv[3]);
 if(first<100||last>212||first>last)return 1;
 gs[gn++]=0;u[0]=1;
 for(int n=2;n<=211;n++){
   int t=n,i=-1;
   for(int j=0;j<6;j++)while(t%P[j]==0){i=j;t/=P[j];}
   if(t==1)blk[i].push_back(n);
 }
 int total=1;for(auto &b:blk)total+=b.size();assert(total==100);
 started=clock();
 for(m=first;m<=last;m++){
   for(int d=2;d<=m;d++)if(m%d==0){cyc[0]=d;groups(1,d,m/d);}
 }
 printf("DONE [%d,%d] survivors=%lld\n",first,last,survive);
}
