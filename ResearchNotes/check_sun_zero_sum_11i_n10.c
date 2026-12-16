#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAX 32
int n,c[MAX],k[MAX],suf[MAX],d,m[2],seen[MAX],B[2][MAX][MAX];
int64_t profiles,large,orbits,surv,checks;
int red(int a,int p){a%=p;return a<0?a+p:a;}
int row(int *R){
 for(int t=0;t<2;t++){
  int p=m[t],v[MAX];
  for(int i=0;i<=d;i++)v[i]=red(R[i],p);
  int j=0;
  for(;j<d;j++){
   int x=v[j];if(!x)continue;
   int *u=B[t][j];
   if(!u[j]){
    int inv=1;while(x*inv%p!=1)++inv;
    for(int h=j;h<=d;h++)u[h]=v[h]*inv%p;
    break;
   }
   for(int h=j+1;h<=d;h++)v[h]=red(v[h]-x*u[h],p);
  }
  if(j==d&&v[d])return 1;
 }
 return 0;
}
int selections(int r,int left,int sum){
 if(!left){
  if(sum%n)return 0;
  int v[MAX]={0};
  for(int i=1;i<r;i++)if(k[i]){
   if(k[i]==c[i])v[2*(i-1)+1]=1;
   else{
    v[2*(i-1)]=k[i];
    if(!seen[i]){
     int w[MAX]={0};w[2*(i-1)]=c[i];w[2*(i-1)+1]=-1;
     if(row(w))return 1;
     seen[i]=1;
    }
   }
  }
  v[d]=-sum/n;return row(v);
 }
 if(r==n||suf[r]<left)return 0;
 int hi=c[r]<left?c[r]:left,lo=left-suf[r+1];
 if(lo<0)lo=0;
 for(k[r]=lo;k[r]<=hi;k[r]++)if(selections(r+1,left-k[r],sum+r*k[r]))return 1;
 return 0;
}
int gcd(int a,int b){return b?gcd(b,a%b):a;}
void profiles_rec(int r,int left){
 if(r<n-1){
  for(c[r]=0;c[r]<=left;c[r]++)profiles_rec(r+1,left-c[r]);
  return;
 }
 c[r]=left;profiles++;
 for(int i=1;i<n;i++)if(c[i]>n){large++;return;}
 for(int u=2;u<n;u++)if(gcd(u,n)==1){
  for(int i=1;i<n;i++)if(c[i]!=c[i*u%n]){
   if(c[i]>c[i*u%n])return;
   break;
  }
 }
 orbits++;
 memset(B,0,sizeof B);memset(seen,0,sizeof seen);
 for(int i=n-1;i>=1;i--)suf[i]=suf[i+1]+c[i];
 if(selections(1,n,0)||selections(1,n+1,0)){checks++;return;}
 surv++;
 printf("survivor ");for(int i=1;i<n;i++)printf("%d ",c[i]);puts("");fflush(stdout);
}
int main(int argc,char **argv){
 n=argc==2?atoi(argv[1]):10;
 if(n!=6 && n!=10)return 2;
 d=2*(n-1);m[0]=2;m[1]=n/2;
 profiles_rec(1,2*n-1);
 printf("n=%d profiles=%lld high=%lld checked_orbits=%lld inconsistent=%lld survivors=%lld\n",n,(long long)profiles,(long long)large,(long long)orbits,(long long)checks,(long long)surv);
 return surv?1:0;
}
