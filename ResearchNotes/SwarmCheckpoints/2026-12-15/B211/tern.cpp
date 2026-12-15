// Trial nonnegative correlation relaxation using ternary singleton phases.
#include <algorithm>
#include <cassert>
#include <complex>
#include <cmath>
#include <cstdio>
#include <vector>
#include <numeric>
#include <array>
#include <utility>
using namespace std;
using C=complex<double>;
using I=array<int,3>;
const C om=polar(1.,acos(-1.)*2/3),O[]={1.,om,conj(om)};
constexpr int n=20,l=231,m=213;
constexpr double eps=1e-8;
I vec[l];int at[21][21];C K[l][l];
void init(){
 int h=0;for(int i=0;i<=n;i++)for(int j=0;i+j<=n;j++){
   vec[h]={n-i-j,i,j};at[i][j]=h++;
 }
 assert(h==l);
 for(int k=0;k<l;k++){
    C p[21][21]{};p[0][0]=1;
    int t=0;
    for(int a=0;a<3;a++)for(int i=0;i<vec[k][a];i++){
       ++t;for(int j=t;j>=0;j--)for(int b=t-j;b>=0;b--){
         C z=p[j][b]*double(t-j-b);
         if(j)z+=p[j-1][b]*double(j)*O[a];
         if(b)z+=p[j][b-1]*double(b)*conj(O[a]);
         p[j][b]=z/double(t);
       }
    }
    for(int a=0;a<l;a++)K[a][k]=p[vec[a][1]][vec[a][2]];
 }
}
int misses[2][22]={{11,14,25,29,31,35,42,50,59,71,72,79,110,138,150,152,174,192,194},{20,30,44,61,75,91,96,100,101,111,132,147,150,157,160,170,174,197,198,202,208,210}};
int order(int j){return j?213:210;}
int countA(int j){return j?22:19;}
double mass[2][m][l];
C z[2][m][m],mu[2][m],co[2][m][l];double rr[2][m][l],lost;
void gen(){
  for(int d=0;d<2;d++){
    int h=order(d),q=countA(d);
    for(int i=0;i<h;i++){
       for(int t=0;t<h;t++)z[d][i][t]=polar(1.,2*acos(-1.)*((i*t)%h)/h);
       C a=0;for(int t=0;t<q;t++)a+=z[d][i][misses[d][t]];
       mu[d][i]=a/=q;
       double x[3];I r;int u=n;
       for(int j=0;j<3;j++){
          x[j]=n*(1+2*(a*conj(O[j])).real())/3;
          r[j]=(int)floor(x[j]+1e-10);
          assert(r[j]>=0);u-=r[j];x[j]-=r[j];
       }
       assert(0<=u&&u<=2);
       auto w=mass[d][i];
       if(!u)w[at[r[1]][r[2]]]=1;
       else for(int j=0;j<3;j++){
          I a=r;for(int t=0;t<3;t++)if((t==j)==(u==1))a[t]++;
          w[at[a[1]][a[2]]]+=u==1?x[j]:1-x[j];
       }
    }
  }
}
void eval(){
 int bads=0;double worst=1e4;int wab=-1;
 for(int a=0;a<l;a++){
   if(vec[a][2]>vec[a][1])continue;
   int id[2];double mins[2],val=0;
   for(int d=0;d<2;d++){
     int h=order(d);
     for(int i=0;i<h;i++){
        C f=0;for(int k=0;k<l;k++)if(mass[d][i][k]) f+=mass[d][i][k]*K[a][k];
        co[d][i][a]=f;
        if(a==at[1][0])assert(abs(f-mu[d][i])<1e-7);
     }
     int index=-1;double mn=1e4;
     for(int t=0;t<h;t++){
        double tot=0;for(int i=0;i<h;i++)tot+=(co[d][i][a]*z[d][i][t]).real();
        rr[d][t][a]=tot;
        if(tot<mn)mn=tot,index=t;
     }
     id[d]=index;mins[d]=mn;val+=mn*(d+1);
   }
   if(val<-eps||vec[a][1]+vec[a][2]<=4||vec[a][1]+vec[a][2]>=19)
     printf("a,b %2d,%2d MIN % .8f (%3d) % .8f (%3d)  total % .8f \n",vec[a][1],vec[a][2],mins[0],id[0],mins[1],id[1],val);
   if(val<-eps)bads++;
   if(worst>val)worst=val,wab=a;
 }
 lost=-(rr[0][0][at[1][1]]+2*rr[1][0][at[1][1]]);
 printf("bad %d worst %.9f at %d,%d gap %.9f\n",bads,worst,vec[wab][1],vec[wab][2],lost);
}
int main(){
 init();gen();eval();
}
