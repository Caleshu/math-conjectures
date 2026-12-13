// Generic, direct prime-exponent injection search, one prime at a time.
#include <cstdlib>
#include <cstdio>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std;
const int D=512;
bool prime[D];int h[D], v[D], p[D], add[D][D],K,N,d;
long long c[D]; int stop;
vector<int> block[D];
int w2;
void dfs(int i){
 c[i]++;
 if(i==stop){return;}
 if(i==d||block[i].size()==1){
    int z=0;
    for(int j=i;j<d;j++){while(v[z])z++;h[p[j]]=z++;}
    printf("witness\n");for(int j=0;j<d;j++)printf("%d:%d ",p[j],h[p[j]]);puts("");
    for(int j=1;j<=N;j++)for(int k=1;k<j;k++)if(h[j]==h[k])abort();
    exit(0);
 }
 int q=p[i],low=0,high=K;
 if(i==0){low=w2;high=low+1;}
 else if(q*q>N&&p[i-1]*p[i-1]>N&&block[i].size()==block[i-1].size())low=h[p[i-1]]+1;
 for(int x=low;x<high;x++){
   if(v[x])continue;
   int count=0;
   for(int n:block[i]){
      int y=add[x][h[n/q]];if(v[y])break;v[y]=1;h[n]=y;count++;
   }
   if(count==int(block[i].size()))dfs(i+1);
   for(int j=0;j<count;j++)v[h[block[i][j]]]=0;
 }
}
int main(int argc,char**argv){
 if(argc!=5)return 1;
 N=atoi(argv[1]);K=atoi(argv[2]);w2=atoi(argv[4]);
 if(N<1||K>=D||w2<1||w2>=K)return 2;stop=6;
 for(int i=2;i<=N;i++){
    if(i==169)continue;
    int j=d-1;while(j>=0&&i%p[j])j--;
    if(j<0){p[d]=i;j=d++;}
    block[j].push_back(i);
 }
 for(int a=0;a<K;a++)for(int b=0;b<K;b++){
   if(argv[3][0]=='V') add[a][b]=((a%2)^(b%2))+2*((a/2+b/2)%(K/2));
   else add[a][b]=(a+b)%K;
 }
 v[0]=1;auto t=clock();dfs(0);
 printf("N=%d K=%d %s w2=%d t=%.3f\n",N,K,argv[3],w2,(clock()-t)/double(CLOCKS_PER_SEC));
 for(int i=0;i<d&&c[i];i++)printf("%d:%lld ",p[i],c[i]);puts("");
}
