// Scalar tests for 2-step sequences periodic modulo n.
#include <algorithm>
#include <array>
#include <vector>
#include <set>
#include <cstdio>
#include <cassert>
#include <cstdlib>
#include <ctime>
using namespace std;
using U=unsigned;
constexpr U q=64661,root=36481;
U iv[q],y[53][53];int v[64],n;constexpr int m[]={106,53,26,13,7,3,2,1};
int mod(int x){int t=x%53;return t<0?t+53:t;}
U mul(U x,U y){return x*y%q;}
U sub(U x,U y){return x>=y?x-y:(x+q)-y;}
U add(U x,U y){U z=x+y;return z<q?z:z-q;}
void prep(){
    for(int i=2;i*i<=int(q);i++)assert(q%i);
    iv[1]=1;for(U i=2;i<q;i++)iv[i]=q-mul(q/i,iv[q%i]);
    U z=1;for(int k=0;k<53;k++){
        y[k][0]=1;for(int i=1;i<53;i++)y[k][i]=mul(z,y[k][i-1]);
        z=mul(z,root);if(k<52)assert(z!=1);
    }
    assert(z==1);
}

int logx[q],pairx[q];int tot;
void extprep(){
 prep();
 fill(logx,logx+q,-1);fill(pairx,pairx+q,-1);
 for(int j=0;j<53;j++){logx[y[1][j]]=j;for(int k=0;k<=j;k++){
   int b=add(y[1][k],y[1][j]);assert(pairx[b]==-1);pairx[b]=k*53+j;
 }}
}
int ranks[10],solves[8];
bool word(){
    // No six-state repeats within distance six. Further repeats imply
    // equality throughout the common parts, even on reflection.
    for(int i=0;i<=n-6;i++)for(int j=i;j<=n-6;j++){
        if(j!=i&&equal(v+i,v+i+6,v+j)){
            if(j-i<=7||!equal(v,v+n-(j-i),v+j-i))return false;
        }
        int d=0;while(d<6&&v[i+d]==v[j+5-d])d++;
        if(d==6){
            for(int a=i-1,b=j+6;a>=0&&b<n;a--,b++)if(v[a]!=v[b])return false;
            for(int a=i+6,b=j-1;a<=b;a++,b--)if(v[a]!=v[b])return false;
        }
    }
    return true;
}
int E[120][9],rows;
void build(){
 rows=0;
 for(int i=0;i<=n-7;i++)for(int dx:{1,-1}){
    int w=0,h=0;int* b=E[rows++];b[0]=0;
    for(int j=1;j<8;j++){
      int k=i+(dx>0?j-1:7-j);
      w+=v[k];if(w>=53)w-=53;b[j]=w;h-=m[j]*w;
    }
    b[8]=mod(h);
 }
}
int solve(int k,U* o){
    U a[120][9];
    for(int i=0;i<rows;i++){
       for(int j=0;j<8;j++)a[i][j]=y[k][E[i][j]];
       a[i][8]=sub(0,y[k][E[i][8]]);
    }
    int t=0;
    for(int j=0;j<8;j++){
        int i=t;while(i<rows&&!a[i][j])i++;
        if(i==rows)continue;
        if(t!=i)for(int h=j;h<=8;h++)swap(a[t][h],a[i][h]);
        U inv=iv[a[t][j]];
        for(int l=j;l<=8;l++)a[t][l]=mul(a[t][l],inv);
        for(int h=t+1;h<rows;h++){
            U u=a[h][j];if(!u)continue;
            for(int l=j+1;l<=8;l++)a[h][l]=sub(a[h][l],mul(u,a[t][l]));
        }
        ++t;
    }
    for(int j=t;j<rows;j++)if(a[j][8])return -1;
    if(t==8)for(int j=7;j>=0;j--){
       U u=a[j][8];for(int h=7;h>j;h++)u=sub(u,mul(a[j][h],o[h]));o[j]=u;
    }
    return t;
}
int qms[8][53];
bool masks(){
 for(int a=0;a<53;a++)for(int c=0;c<53;c++){
   bool ok=true;
   for(int j=7;j>=0&&ok;j--){
     if(!qms[j][(c+j*a)%53])ok=false;
     if(j)for(int i=0;i<53;i++)if(qms[j][i]>qms[j-1][mod(i-a)])ok=false;
   }
   if(ok)return true;
 }
 return false;
}
int inspect(){
 if(!word())return 0;
 build();U A[53][8]{};int w=-1,h=-1;bool sing=false;
 for(int j=0;j<8;j++)A[0][j]=m[j];
 for(int k=1;k<53;k++){
   int r=solve(k,A[k]);
   if(k==1)ranks[r+1]++;
   if(r<0)return 0;
   if(r<8){
      if(k==1)return 1;
      sing=true;continue;
   }
   if(k==1){w=logx[A[1][7]];h=pairx[A[1][6]];if(w<0||h<0)return 0;}
   if(y[k][w]!=A[k][7]||add(y[k][h/53],y[k][h%53])!=A[k][6])return 0;
 }
 if(sing)return 2;
 for(int j=7;j>=0;j--){
   int total=0;
   for(int a=0;a<53;a++){
     U s=0;for(int k=0;k<53;k++)s=add(s,mul(A[k][j],y[k][(53-a)%53]));
     int r=qms[j][a]=mul(s,iv[53]);if(r>4)return 0;total+=r;
   }
   if(total!=m[j])return 0;
 }
 if(!masks())return 0;
 return 3;
}
bool minimal(int d,int e){
 int A[]={0,1,d,e};
 for(int i:A)for(int j:A)if(i!=j){
   int k=1;while(mod(k*(j-i))!=1)k++;
   int x=53,y=53;
   for(int h:A)if(h!=i&&h!=j){y=mod(k*(h-i));if(y<x)swap(x,y);}
   if(x<d||(x==d&&y<e))return false;
 }
 return true;
}
using W=array<unsigned char,64>;
set<W> words;
clock_t beg;int trials,limit;
void addword(){
  if((++trials&8191)==0&&clock()-beg>limit*CLOCKS_PER_SEC){puts("LIMIT");exit(2);}
  int t=inspect();solves[t]++;
  if(t){W u{};for(int i=0;i<n;i++)u[i]=v[i];words.insert(u);}
}
int alphabet[4],na;
void rec(int j){
  if(j==n){addword();return;}
  for(int z=0;z<na;z++){v[j]=alphabet[z];rec(j+1);}
}
void run(int d,int e,int last){
  n=10;words.clear();fill(solves,solves+8,0);
  alphabet[0]=0;alphabet[1]=1;alphabet[2]=d;alphabet[3]=e;na=4;
  rec(0);
  while(true){
     printf("d %d %d n %d singular %d %d possible %d survivors %zu\n",d,e,n,solves[1],solves[2],solves[3],words.size());
     if(n==last||words.empty())break;
     set<W> prev;words.swap(prev);fill(solves,solves+8,0);n++;
     for(auto u:prev){
        W h{};for(int j=0;j<n-1;j++)v[j]=u[j];
        for(int j=1;j<n-1;j++)h[j-1]=u[j];
        for(int z=0;z<na;z++){
           h[n-2]=v[n-1]=alphabet[z];
           if(prev.count(h))addword();
        }
     }
  }
  int r=0;
  for(auto a:words){
     if(r++>=12)break;
     printf("WORD");for(int i=0;i<n;i++)printf(" %d",int(a[i]));puts("");
  }
  fflush(stdout);
}
int main(int argc,char**argv){
 assert(argc==3);extprep();beg=clock();limit=atoi(argv[2]);int last=atoi(argv[1]);assert(last>=10&&last<=60);
 int count=0;for(int d=2;d<53;d++)for(int e=d+1;e<53;e++)if(minimal(d,e)){run(d,e,last);count++;}printf("SETS %d\n",count);
 printf("DONE %d %.3f\n",trials,double(clock()-beg)/CLOCKS_PER_SEC);
}
