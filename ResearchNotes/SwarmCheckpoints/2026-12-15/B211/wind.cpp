// Necessary partial product law for linked floors in disconnected gap case
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cassert>
using namespace std;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
int x[212],y[212],hit[8][106],xs[212],ys[212],cnt;
int k,l,orig,sz,cap,low,high,kk,ox,oy;
int label[212],used[212],prod[212][212],hh[212][212];
bool nt[212];
long long trials,nodes[28];
int inputs[27][24],num[27],f[212][16],nf[212];
clock_t start;
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(const char* what){
 printf("%s k=%d l=%d o=%d t=%.3f tries=%lld ",what,k,l,orig,elapsed(),trials);
 for(int j=0;j<=sz&&nodes[j];j++)printf("%d:%lld ",j?P[j-1]:1,nodes[j]);puts("");fflush(stdout);
}
inline int mult(int a,int b){
   return hit[(x[a]+x[b]+ox)&7][(y[a]+y[b]+oy)%106];
}
void dfs(int i){
  ++nodes[i];
  if(i==sz){
    if(nodes[i]<4){report("candidate");for(int j=0;j<i;j++)printf(" %d.%d",x[label[P[j]]],y[label[P[j]]]);puts("");}
    return;
  }
  int p=P[i];
  for(int w=i>=7&&211/p==211/P[i-1]?label[P[i-1]]+1:1;w<=211;w++){
    if(used[w])continue;
    if((++trials&1048575)==0&&elapsed()>cap){report("LIMIT");exit(2);}
    label[p]=w;used[w]=p;int t=0;
    for(;t<num[i];t++){
       int n=inputs[i][t],v=mult(w,label[n/p]);
       if(used[v])break;
       bool ok=true;
       for(int h=0;h<nf[n];h++){
          int a=f[n][h];
          if(mult(label[a],label[n/a])!=v){ok=false;break;}
       }
       if(!ok)break;
       label[n]=v;used[v]=n;
    }
    if(t==num[i])dfs(i+1);
    while(t)used[label[inputs[i][--t]]]=0;
    used[w]=0;
  }
}
int main(int argc,char**argv){
 if(argc!=6)return 1;
 kk=atoi(argv[1]);low=atoi(argv[2]);high=atoi(argv[3]);sz=atoi(argv[4]);cap=atoi(argv[5]);assert(low>=1&&low<=high&&high<=51&&sz>0&&sz<=27);
 for(int n=2;n<=211;n++){
   int i=26;while(i>=0&&n%P[i])i--;
   if(i<0||n==P[i])continue;
   assert(num[i]<24);inputs[i][num[i]++]=n;
   for(int a=2;a*a<=n;a++)if(n%a==0&&a!=P[i]&&n/a!=P[i])f[n][nf[n]++]=a;
 }
 start=clock();used[0]=-1;
 for(k=1;k<=2;k++)if(!kk||k==kk)for(l=low;l<=high;l++){
   cnt=0;
   for(auto& r:hit)fill(r,r+106,0);
   for(int i=0;i<8;i++)for(int j=0;j<106;j++){
      int r=i%2,t=j%2;
      bool inX=r?(i/2>=k&&i/2<3):i/2<k;
      bool inY=t?(j/2>=l&&j/2<52):j/2<l;
      if((r==t)?(inX&&!inY):(!inX&&inY)){
       cnt++; x[cnt]=i;y[cnt]=j;
       for(int dx=0;dx<2;dx++)for(int dy=0;dy<2;dy++){
         int& old=hit[(i-dx+8)%8][(j-dy+106)%106];
         assert(old==0);old=cnt;
       }
      }
   }
   assert(cnt==211);
   for(orig=1;orig<=211;orig++){
      ox=8-x[orig];oy=106-y[orig];label[1]=orig;used[orig]=1;
      dfs(0);
      used[orig]=0;
   }
 }
 report("DONE");
}
