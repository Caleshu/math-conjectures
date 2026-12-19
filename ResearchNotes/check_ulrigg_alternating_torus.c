#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,d,m,deg[32],dart[32][4],from[64],to[64],face[64],nxt[64];
static void insert(int a,int b){dart[a][deg[a]++]=d;from[d]=a;to[d++]=b;dart[b][deg[b]++]=d;from[d]=b;to[d++]=a;}
static int rotation(uint32_t mask,int z,int verbose){
  int f=0,need=m-n;uint64_t seen=0;
  for(int u=0;u<n;u++)if(u!=z){
    int a=dart[u][0],b=dart[u][1],c=dart[u][2];
    if(mask>>u&1){int tmp=b;b=c;c=tmp;}
    nxt[a^1]=b;nxt[b^1]=c;nxt[c^1]=a;
  }
  for(int j=0;j<d;j++){
    if((seen>>j)&1)continue;
    uint32_t used=0;int h=j;
    if(++f>need)return 0;
    do {
      int u=from[h];if((used>>u)&1)return 0;
      used|=1u<<u;seen|=1ull<<h;face[h]=f-1;h=nxt[h];
    }while(h!=j);
  }
  if(f!=need)return 0;
  uint32_t adjacent[32]={0};
  for(int j=0;j<d;j+=2){int a=face[j],b=face[j+1];if(a==b||(adjacent[a]>>b&1))return 0;adjacent[a]|=1u<<b;adjacent[b]|=1u<<a;}
  if(verbose){
    printf("faces: ");
    for(int j=0;j<d;j++){int h=nxt[j];while(h>j)h=nxt[h];if(h!=j)continue;h=j;printf("[");do{printf(" %d",from[h]);h=nxt[h];}while(h!=j);printf(" ]");}
    puts("");
  }
  return 1;
}
int main(void){
char g[256];int line=0;long long checked=0;int found=0;
while(fgets(g,sizeof g,stdin)){
 if(g[0]=='>'||g[0]=='\n')continue;
 int N=g[0]-63;if(N<6||N>22)abort();++line;
 int E[36][2],M=0,k=0;
 for(int j=1;j<N;j++)for(int i=0;i<j;i++,k++)
  if(((g[1+k/6]-63)>>(5-k%6))&1){E[M][0]=i;E[M++][1]=j;}
 if(M*2!=N*3)abort();
 for(int h=0;h<M;h++){
  int a=E[h][0],b=E[h][1],map[32],q=0,z=N-2,aa[2],bb[2],ia=0,ib=0;
  for(int j=0;j<N;j++)map[j]=(j==a||j==b)?z:q++;
  n=N-1;d=0;memset(deg,0,sizeof deg);
  for(int j=0;j<M;j++)if(j!=h){
    int u=E[j][0],v=E[j][1];
    if(u==a)aa[ia++]=d;
    if(v==a)aa[ia++]=d+1;
    if(u==b)bb[ib++]=d;
    if(v==b)bb[ib++]=d+1;
    insert(map[u],map[v]);
  }
  if(ia!=2||ib!=2||deg[z]!=4)abort();
  for(int j=0;j<n;j++){if(deg[j]!=(j==z?4:3))abort();}
  int rot[]={aa[0],bb[0],aa[1],bb[1]};for(int j=0;j<4;j++)nxt[rot[j]^1]=rot[(j+1)%4];
  m=d/2;int edgefound=0;
  for(uint32_t s=0;s<(1u<<z);s++){checked++;if(rotation(s,z,0)){
   printf("candidate %d edge %d,%d (z=%d), mask %u, graph %s",line,a,b,z,s,g);rotation(s,z,1);found++;edgefound=1;break;
  }}
  if(edgefound)fflush(stdout);
 }
 fprintf(stderr,"row %d done, candidates %d rotations %lld\n",line,found,checked);
}
}
