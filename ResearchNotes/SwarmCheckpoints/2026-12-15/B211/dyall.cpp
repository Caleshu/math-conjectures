// Two mask equations in F31[C53]. All coefficients of either mask are ≤26.
#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;
constexpr int p=53,q=31;
int v[p][p+1],inv[q],B[p],K[p],mn;
int mod(int a,int b=q){int t=a%b;return t<0?t+b:t;}
int solve(int n,int f[],int x[],int g[]){
    for(int j=0;j<p;j++){for(int i=0;i<p;i++)v[j][i]=mod(f[mod(j-i,p)]+1);v[j][p]=mod(g[j]+n);}
    int r=0;
    for(int c=0;c<p;c++){
        int i=r;while(i<p&&!v[i][c])i++;
        if(i==p)continue;
        if(i!=r)swap(v[i],v[r]);
        int h=inv[v[r][c]];
        for(int j=c;j<=p;j++)v[r][j]=mod(h*v[r][j]);
        for(int z=0;z<p;z++)if(z!=r&&v[z][c]){
            int u=v[z][c];
            for(int j=c;j<=p;j++)v[z][j]=mod(v[z][j]-u*v[r][j]);
        }
        r++;
    }
    for(int i=r;i<p;i++)if(v[i][p])return -1;
    if(r<p)return 0;
    int s=0;
    for(int j=0;j<p;j++)s+=(x[j]=v[j][p]);
    return s==n?1:-1;
}
void prod(int f[],int a,int b,int c,int d,int u){
    f[mod(a+c,p)]+=u;f[mod(a+d,p)]-=u;f[mod(b+c,p)]-=u;f[mod(b+d,p)]+=u;
}
void report(int d,int e){
    printf("d=%d e=%d B",d,e);for(int i=0;i<p;i++)for(int t=0;t<B[i];t++)printf(" %d",i);
    printf(" K");for(int i=0;i<p;i++)for(int t=0;t<K[i];t++)printf(" %d",i);puts("");
}
int main(){
    for(int i=1;i<q;i++)for(int j=1;j<q;j++)if(i*j%q==1)inv[i]=j;
    for(int g:{7,11,13}){int M=211/g,J=M/g;int cnt=0,sing=0,kk=0,bb=0;
    for(int d=2;d<p;d++)for(int e=0;e<p;e++)if(e!=d&&e!=1){
        cnt++;
        int D[p]{},U[p]{},V[p]{};
        prod(D,1,0,d+e,1,1);prod(D,d,0,1+d,1,-1);
        prod(U,1,0,-J,-M*d-J*e,1);prod(U,d,0,-J,-M-J*d,-1);
        prod(V,-J,-M-J*d,d+e,1,1);prod(V,-J,-M*d-J*e,1+d,1,-1);
        int k=solve(J,D,K,U),b=solve(M-J,D,B,V);
        if(k<0||b<0){kk+=k>0;continue;}
        if(!k||!b){printf("SINGULAR d=%d e=%d\n",d,e);sing++;continue;}
        kk++;bb++;if(bb<=12)report(d,e);
    }
    printf("DONE prime %d test %d sing %d feasible K %d both %d\n",g,cnt,sing,kk,bb); }
}
