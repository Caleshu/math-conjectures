#include <cstdio>
#include <vector>
#include <array>
#include <ctime>
#include <cstdlib>
#include <algorithm>
using namespace std;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr int maxd=10;
struct Vec {int n=1,v[maxd]{};};
vector<Vec> terms[maxd];
int a[maxd],b[maxd],side[maxd],order[maxd],rot[4],iota,secs,maxi;
unsigned long long countok[maxd],tries[maxd],steps;
clock_t start;
void dump(int i,int k){
 printf("case %d at n=%d: ",iota,P[i-1]);
 for(int j=0;j<i;j++)printf("%d=(%d,%d;%d) ",P[j],a[j],b[j],side[j]);printf("order");for(int j=0;j<k;j++)printf(" %d",P[order[j]]);puts("");fflush(stdout);
}
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(){
 printf("t=%.3f ",elapsed());for(int j=1;j<=maxi;j++)printf("%d:%llu/%llu ",P[j-1],countok[j],tries[j]);puts("");fflush(stdout);
}
// Vary all active exponents at a cascade base, keeping inactive exponents at zero.
bool test(int n,int k){
 if(!n)return true;
 int m=terms[n-1].size(),row[212],co[212][maxd+1],h=0;
 for(auto&v:terms[n-1]){
    int l=0,r=0,s=0;
    for(int j=0;j<n;j++)if(!a[j]){
        if(side[j])r+=v.v[j]*b[j];else l+=v.v[j]*b[j];
    }
    for(int j=0;j<k;j++){
        int p=order[j],e=v.v[p];
        int t=(s+e*a[p])&3;
        // current exponent x has scale s_x. contribution
        // of center c_p via s(t) c_p - s'(t)c_p
        int u=b[p]; // active uses the center, not the translation
        l+=rot[s]*u;
        co[h][j]=l%53;l=-rot[t]*u;s=t;
    }
    co[h][k]=((l+rot[s]*r)%53+53)%53;
    for(int j=0;j<=k;j++)if(co[h][j]<0)co[h][j]+=53;
    row[h++]=s;
 }
 int end=1<<(2*k);
 for(int q=0;q<end;q++){
    unsigned long long seen[4]{};
    int w[maxd+1];w[0]=1;
    for(int j=1,z=q;j<=k;j++,z>>=2)w[j]=rot[z&3];
    for(int j=0;j<m;j++){
       int x=co[j][0];for(int l=1;l<=k;l++)x+=co[j][l]*w[l];
       auto d=1ull<<(x%53);auto& t=seen[row[j]];if(t&d)return false;t|=d;
    }
 }
 return true;
}
void dfs(int n,int k){
 ++tries[n];
 if(++steps%65536==0&&elapsed()>secs){report();exit(2);}
 if(!test(n,k))return;
 ++countok[n];
 if(n==maxi){if(countok[n]<=5)dump(n,k);return;}
 for(int r=0;r<4;r++){
    if(r==2&&P[n]<=13)continue;
    if(n<2&&r)continue;
    if(n==2&&r!=1)continue;
    a[n]=r;
    if(!r){
       for(side[n]=0;side[n]<(n?2:1);side[n]++)for(b[n]=1;b[n]<(n?53:2);b[n]++)dfs(n+1,k);
    }else{
       side[n]=2;
       for(int j=0;j<=k;j++){
          for(int v=k;v>j;v--)order[v]=order[v-1];order[j]=n;
          for(b[n]=0;b[n]<(n==2?1:53);b[n]++)dfs(n+1,k+1);
          for(int v=j;v<k;v++)order[v]=order[v+1];
       }
    }
 }
}
int main(int argc,char**argv){
 if(argc!=3)return 1;
 maxi=atoi(argv[1]);secs=atoi(argv[2]);if(maxi<3||maxi>6)return 1;
 for(int j=0;j<maxi;j++){
    if(j==0)terms[j].push_back(Vec{});else terms[j]=terms[j-1];
    for(int m=0;m<(int)terms[j].size();m++){
       Vec v=terms[j][m];v.n*=P[j];v.v[j]++;if(v.n<=211)terms[j].push_back(v);
    }
 }
 start=clock();
 for(int i:{23,30}){iota=i;rot[0]=1;rot[1]=i;rot[2]=52;rot[3]=53-i;dfs(0,0);report();}
}
