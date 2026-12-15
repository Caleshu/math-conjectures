#define main firstMain
#include "d3fixed.cpp"
#undef main
U y[53][53];
int v[12];
int solve(int n){
    int m[]={0,n==3?49:47,16,5};
    U F[5][53]{};for(int j=1;j<n;j++)F[j][0]=m[j];
    bool sing=false;
    for(int k=1;k<53;k++){
        U a[5][6]={};U* X=y[k];
        for(int i=0;i<n;i++){
            a[i][0]=1;int w=0,h=0;
            for(int j=1;j<n;j++){
                w=(w+v[(i+j-1)%n])%53;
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
            for(int h=0;h<n;h++)if(h!=t){
                U u=a[h][j];for(int l=j;l<=n;l++)a[h][l]=sub(a[h][l],mul(u,a[t][l]));
            }
            ++t;
        }
        for(int j=t;j<n;j++)if(a[j][n])return 0;
        if(t<n)sing=true;
        else for(int j=1;j<n;j++)F[j][k]=a[j][n];
    }
    if(sing)return 1;int masks[5][53]{};
    for(int j=1;j<n;j++){
        int total=0;
        for(int a=0;a<53;a++){
            U z=0;
            for(int k=0;k<53;k++)z=add(z,mul(F[j][k],y[k][(53-a)%53]));
            total+=(masks[j][a]=mul(z,iv[53]));if(total>m[j])return 0;
        }
        if(total!=m[j])return 0;
    }
    if(n==4&&v[2]==0&&v[3]!=0)for(int j=1;j<n;j++){printf("block %d",j);for(int a=0;a<53;a++)for(int b=0;b<masks[j][a];b++)printf(" %d",a);puts("");}return 2;
}
int main(){
    prep();for(int k=0;k<53;k++)for(int i=0;i<53;i++)y[k][i]=power(root,k*i);
    v[1]=1;
    for(int n:{3,4}){
        int cnt[3]{};
        for(v[2]=0;v[2]<53;v[2]++)for(v[3]=0;v[3]<(n==3?1:53);v[3]++){
            int q=solve(n);cnt[q]++;
            if(q&&cnt[q]<20)printf("n=%d %d %d type=%d\n",n,v[2],v[3],q);
        }
        printf("DONE n=%d excluded=%d singular=%d nonsingular=%d\n",n,cnt[0],cnt[1],cnt[2]);
    }
}
