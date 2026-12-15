// Scalar tests for 2-step sequences periodic modulo n.
#include <algorithm>
#include <cstdio>
#include <cassert>
#include <cstdlib>
#include <ctime>
using namespace std;
using U=unsigned;
constexpr U q=64661,root=36481;
U iv[q],y[53][53];int v[16],n;int m[9];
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
int ir[53];bool pairOK[q];
bool solve(U* X,U F[][53],int k,bool& sing){
    U a[8][9]{};
    for(int i=0;i<n;i++){
        a[i][0]=1;int w=0,h=0;
        for(int j=1;j<n;j++){
            w+=v[(i+j-1)%n];if(w>=53)w-=53;
            a[i][j]=X[w];h-=m[j]*w;
        }
        a[i][n]=sub(0,X[mod(h)]);
    }
    int t=0;
    for(int j=0;j<n;j++){
        int i=t;while(i<n&&!a[i][j])i++;
        if(i==n)continue;
        if(t!=i)swap(a[t],a[i]);
        U inv=iv[a[t][j]];
        for(int l=j;l<=n;l++)a[t][l]=mul(a[t][l],inv);
        for(int h=t+1;h<n;h++){
            U u=a[h][j];
            for(int l=j+1;l<=n;l++)a[h][l]=sub(a[h][l],mul(u,a[t][l]));
        }
        ++t;
    }
    for(int j=t;j<n;j++)if(a[j][n])return false;
    if(t<n)sing=true;
    else for(int j=n-1;j>=1;j--){
       U x=a[j][n];for(int l=j+1;l<n;l++)x=sub(x,mul(a[j][l],F[l][k]));F[j][k]=x;
       if(j==6&&k==1&&!pairOK[x])return false;
    }
    return true;
}
int hist[4],trials;int masks[8][53],bound;
clock_t began;
int inspect(){
    U F[8][53]{};for(int j=1;j<n;j++)F[j][0]=m[j];
    bool sing=false;
    for(int k=1;k<53;k++)if(!solve(y[k],F,k,sing))return 0;
    if(sing)return 1;
    for(int j=n-1;j>0;j--){
        int total=0;
        for(int a=0;a<53;a++){
            U z=0;for(int k=0;k<53;k++)z=add(z,mul(F[j][k],y[k][(53-a)%53]));
            total+=(masks[j][a]=mul(z,iv[53]));if(total>m[j])return 0;
        }
        if(total!=m[j])return 0;
    }
    return 2;
}
bool canonical(){
    for(int d:{1,6})for(int k=0;k<7;k++){
        int c=mod(v[(k+d)%7]-v[k]);if(!c)continue;
        int r=ir[c];
        for(int j=2;j<n;j++){
            int h=mod((v[(k+d*j)%7]-v[k])*r);
            if(h<v[j])return false;
            if(h>v[j])break;
        }
    }
    return true;
}
void rec(int j){
    if(j<n){for(v[j]=0;v[j]<53;v[j]++)rec(j+1);return;}
    if(!canonical())return;
    if((++trials&4095)==0&&clock()-began>bound*CLOCKS_PER_SEC){puts("LIMIT");exit(2);}
    int s=inspect();hist[s]++;
    if(s&&hist[s]<40){
        printf("CASE %d",s);for(int i=0;i<n;i++)printf(" %d",v[i]);puts("");
        if(s==2)for(int i=1;i<n;i++){
            printf("mask %d",i);for(int r=0;r<53;r++)for(int t=0;t<masks[i][r];t++)printf(" %d",r);
            puts("");
        }
    }
}
int main(int argc,char**argv){
    assert(argc==3);prep();n=atoi(argv[1]);bound=atoi(argv[2]);assert(n==7);for(int i=0;i<53;i++)for(int j=0;j<53;j++){if(i*j%53==1)ir[i]=j;pairOK[add(y[1][i],y[1][j])]=true;}
    v[1]=1;for(int j=0;j<=7;j++)m[j%n]+=(211>>j)-(211>>(j+1));
    began=clock();rec(2);
    printf("DONE n %d hist %d %d %d time %.3f\n",n,hist[0],hist[1],hist[2],double(clock()-began)/CLOCKS_PER_SEC);
}
