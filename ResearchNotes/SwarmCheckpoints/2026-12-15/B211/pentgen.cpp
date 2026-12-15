// A finite trial for a nonnegative pairwise relaxation, not a coloring.
#include <algorithm>
#include <array>
#include <vector>
#include <cmath>
#include <complex>
#include <cassert>
#include <numeric>
#include <cstdio>
#include <ctime>
using namespace std;
using C=complex<double>;using I=array<int,5>;
constexpr int total=20,q=10626,N=213;

const double pi=acos(-1.);
C root[5],z[2][N][N];
I v[q];int rev[21][21][21][21],neg[q];double logmn[q],scale[q];
int idx(I w){return rev[w[1]][w[2]][w[3]][w[4]];}
int misses[2][22]={{11,14,25,29,31,35,42,50,59,71,72,79,110,138,150,152,174,192,194},{20,30,44,61,75,91,96,100,101,111,132,147,150,157,160,170,174,197,198,202,208,210}};
int order(int j){return j?213:210;}
int countA(int j){return j?22:19;}

C Z1[q],Z2[q];
struct State{int pos;double a;};
vector<State> prob[2][N];
double u1=0.95,v1=1.025,bal=0.098,pseudo=0.997,single=0.997,excess=0.01;
double variance[2][N];C target[2][N];
void init(){
 for(int i=0;i<5;i++)root[i]=polar(1.,2*pi*i/5);
 int k=0;
 for(int i=0;i<=20;i++)for(int j=0;j+i<=20;j++)for(int a=0;a+i+j<=20;a++)for(int b=0;b+a+i+j<=20;b++){
    v[k]={20-i-j-a-b,i,j,a,b};rev[i][j][a][b]=k;
    logmn[k]=lgamma(21.);
    for(int s=0;s<5;s++){
       logmn[k]-=lgamma(v[k][s]+1.);
       Z1[k]+=double(v[k][s])*root[s];Z2[k]+=double(v[k][s])*root[(2*s)%5];
    }
    scale[k]=exp(logmn[k]/2);k++;
 }
 assert(k==q);
 for(int i=0;i<q;i++){I w=v[i];reverse(w.begin()+1,w.end());neg[i]=idx(w);}
 for(int d=0;d<2;d++){
    int h=order(d),a=countA(d);double u=d?v1:u1,b=d?-bal/2:bal;
    int co[N]{},bad=0;
    for(int i=0;i<a;i++)for(int k=0;k<a;k++)co[(misses[d][i]-misses[d][k]+h)%h]++;
    for(int i=1;i<h;i++)bad+=!co[i];
    double B=20*(19*b-20*(1-u*u)-h*(20*u*u/a-1))/(h-1);
    double gap=380*(b+excess)-400*(1-u*u)+B;
    double lo=10,hi=0;
    for(int i=0;i<h;i++){
       for(int k=0;k<h;k++)z[d][i][k]=polar(1.,2*pi*((i*k)%h)/h);
       C m=0;for(int k=0;k<a;k++)m+=z[d][i][misses[d][k]];
       target[d][i]=i?u*m/double(a):1.;
       double var=B;
       for(int k=1;k<h;k++)var+=gap*(co[k]?-double(bad)/(h-1-bad):1)*z[d][i][k].real()/h;
       variance[d][i]=var;lo=min(lo,var);hi=max(hi,var);
    }
    printf("d=%d var %.7f..%.7f B %.7f Bgap %.7f \n",d,lo,hi,B,gap);
 }
}
constexpr int k=7;using V=array<double,k>;
struct Term {int pos;double b;V x;};
double dot(const V&a,const V&b){return inner_product(a.begin(),a.end(),b.begin(),0.);}
double fit(int d,int t){
 vector<Term> A;
 C m=target[d][t],z=m*m*single;
 C E=m*m*(380*pseudo+20*single-400);
 double B=variance[d][t];
 double h[5];
 for(int r=0;r<5;r++){
    double l=(1+2*(m*conj(root[r])+z*conj(root[(r*2)%5])).real())/5;
    h[r]=log(max(0.00001,l));
 }
 for(int i=0;i<q;i++){
    C x=Z1[i]-m*20.,y=Z2[i]-z*20.;
    if(norm(x)>18||norm(y)>192)continue;
    V w={x.real(),x.imag(),y.real()/3,y.imag()/3,norm(x)-B,(x*x-E).real(),(x*x-E).imag()};
    double b=logmn[i]-norm(x)/B;
    for(int r=0;r<5;r++)b+=h[r]*v[i][r];
    A.push_back({i,b,w});
 }
 V r{};
 vector<double> weight(A.size());
 double error=10;
 for(int it=0;it<40;it++){
    double mat[k][k+1]{};
    double mx=-1e20,tot=0;
    for(int i=0;i<(int)A.size();i++)mx=max(mx,weight[i]=A[i].b+dot(A[i].x,r));
    for(int i=0;i<(int)A.size();i++){
       double a=weight[i]=exp(weight[i]-mx);
       if(a<1e-19)continue;
       tot+=a;
       auto &x=A[i].x;
       for(int j=0;j<k;j++){
          double f=a*x[j];mat[j][k]+=f;
          for(int u=0;u<k;u++)mat[j][u]+=f*x[u];
       }
    }
    V g;error=0;
    for(int j=0;j<k;j++){g[j]=mat[j][k]/tot;error=max(error,abs(g[j]));}
    if(error<1e-11){
       for(int i=0;i<(int)A.size();i++)if(weight[i]/tot>=1e-15)prob[d][t].push_back({A[i].pos,weight[i]/tot});
       return error;
    }
    for(int j=0;j<k;j++)for(int u=0;u<k;u++)mat[j][u]+=(j==u?1e-12*tot:0.)-g[j]*g[u]*tot;
    for(int j=0;j<k;j++){
       double a=mat[j][j];if(abs(a)<1e-14)break;
       for(int u=j;u<=k;u++)mat[j][u]/=a;
       for(int b=0;b<k;b++)if(b!=j){
          double f=mat[b][j];for(int u=j;u<=k;u++)mat[b][u]-=f*mat[j][u];
       }
    }
    V dir{};double step=0;
    for(int j=0;j<k;j++){dir[j]=mat[j][k];step=max(step,abs(dir[j]));}
    double alpha=min(1.,.4/step);
    for(int j=0;j<k;j++)r[j]-=alpha*dir[j];
 }
 return error;
}
int assemble(){
 int bad=0,nc=0,hi=0;
 for(int d=0;d<2;d++)for(int t=1;t<=order(d)/2;t++){
    double e=fit(d,t);
    if(e>1e-8){if(bad<20)printf("miss: %d %d error %.8g\n",d,t,e);bad++;}
    nc+=prob[d][t].size();hi=max(hi,(int)prob[d][t].size());
 }
 printf("FITTED misses %d terms %d hi %d\n",bad,nc,hi);fflush(stdout);
 return bad;
}
struct Rot{
 int a,b;C r[21][21][21]{};vector<array<int,22>> ops;
 Rot(int a_,int b_,C x,C y,C z,C w):a(a_),b(b_){
   double choose[21][21]{};
   for(int h=0;h<=20;h++){
      choose[h][0]=choose[h][h]=1;for(int t=1;t<h;t++)choose[h][t]=choose[h-1][t]+choose[h-1][t-1];
      for(int i=0;i<=h;i++){
         C t[21]{};t[0]=1;
         for(int u=0;u<h;u++)for(int s=u+1;s>=0;s--)t[s]=t[s]*(u<i?y:w)+(s?t[s-1]*(u<i?x:z):C(0));
         for(int j=0;j<=h;j++)r[h][j][i]=t[j]*sqrt(choose[h][i]/choose[h][j]);
      }
   }
   for(int i=0;i<q;i++)if(v[i][a]==0){
      I h=v[i];int n=h[b];array<int,22> u{};u[0]=n;
      for(int t=0;t<=n;t++)h[a]=t,h[b]=n-t,u[t+1]=idx(h);
      ops.push_back(u);
   }
 }
 void apply(C *p){
   C tmp[21],y[21];
   for(const auto &op:ops){
      int h=op[0];auto s=&op[1];
      for(int i=0;i<=h;i++)tmp[i]=p[s[i]];
      for(int j=0;j<=h;j++){
         C a=0;for(int i=0;i<=h;i++)a+=r[h][j][i]*tmp[i];
         y[j]=a;
      }
      for(int i=0;i<=h;i++)p[s[i]]=y[i];
   }
 }
};
vector<Rot> rotations;
C last[q];
void prepare(){
 C F[5][5];for(int i=0;i<5;i++)for(int j=0;j<5;j++)F[i][j]=root[(i*j)%5]/sqrt(5.);
 rotations.reserve(10);
 for(int i=0;i<4;i++)for(int j=i+1;j<5;j++){
   double h=hypot(abs(F[i][i]),abs(F[j][i]));
   C x=F[i][i]/h,y=F[j][i]/h;
   rotations.emplace_back(i,j,x,-conj(y),y,conj(x));
   for(int k=0;k<5;k++){
       C s=F[i][k],t=F[j][k];
       F[i][k]=conj(x)*s+conj(y)*t;F[j][k]=-y*s+x*t;
   }
 }
 for(int i=0;i<q;i++){
    last[i]=9765625./scale[i];
    for(int j=0;j<5;j++)last[i]*=pow(F[j][j],v[i][j]);
 }
}
C data0[2][107][q];
void transform(){
 prepare();
 for(int d=0;d<2;d++)for(int t=1;t<=order(d)/2;t++){
    C *arr=data0[d][t];for(auto w:prob[d][t])arr[w.pos]+=w.a/scale[w.pos];
    for(auto &r:rotations)r.apply(arr);
    for(int i=0;i<q;i++)arr[i]*=last[i];
    assert(abs(arr[0]-1.)<1e-7);
    assert(abs(arr[idx({19,1,0,0,0})]-target[d][t])<1e-7);
    assert(abs(arr[idx({19,0,1,0,0})]-single*target[d][t]*target[d][t])<1e-7);
    assert(abs(arr[idx({18,2,0,0,0})]-pseudo*target[d][t]*target[d][t])<1e-7);
 }
}
int verify(){
 int bad=0,ic=0;double worst=10;int wi=-1;
 int dmin[2]{},gm[2]{};double low[2];
 for(int i=0;i<q;i++)if(neg[i]>=i){
    int special=i==0||i==idx({19,1,0,0,0})||neg[i]==idx({19,1,0,0,0})||i==idx({18,1,0,0,1});
    double total=0;
    for(int d=0;d<2;d++){
       int h=order(d);double s=0;
       for(int t=1;t<=h/2;t++)s+=abs(data0[d][t][i])*(2*t==h?1:2);
       double mn=1-s;int w=-1;
       if(s>0.97){
         ic++;printf("CHECK %d S %.5f vec ",d,s);for(int a:v[i])printf("%d ",a);puts("");mn=1e9;
         for(int g=0;g<h;g++){
            double a=1;
            for(int t=1;t<=h/2;t++)a+=(data0[d][t][i]*z[d][t][g]).real()*(2*t==h?1:2);
            if(a<mn)mn=a,w=g;
         }
       }
       low[d]=mn;gm[d]=w;total+=mn*(1+d);
    }
    if(special||total<.05){
       for(int a:v[i])printf("%d ",a);
       printf(" min=(%.9f @%d)+(2*%.9f @%d) = %.9f\n",low[0],gm[0],low[1],gm[1],total);
    }
    if(!special&&total<worst)worst=total,wi=i;
    if(total< -1e-7)bad++;
 }
 printf("TESTS %d bad %d worst %.12g id %d seconds %.5f\n",ic,bad,worst,wi,double(clock())/CLOCKS_PER_SEC);
 return bad;
}
int main(){
 init();if(assemble())return 1;
 transform();if(verify())return 1;
 FILE*f=fopen("pent.in","w");assert(f);
 for(int d=0;d<2;d++)for(int t=1;t<=order(d)/2;t++){
    int cnt=0;for(auto w:prob[d][t])cnt+=llround(w.a*1e15)>0;
    fprintf(f,"%d %d %d\n",d,t,cnt);
    for(auto w:prob[d][t])if(llround(w.a*1e15))fprintf(f,"%d %lld\n",w.pos,llround(w.a*1e15));
 }
 fclose(f);return 0;
}
