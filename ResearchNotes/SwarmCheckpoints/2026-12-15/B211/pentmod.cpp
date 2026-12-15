// Exact arithmetic check for Delsarte.md.  Keep assertions enabled.
// Input pent.in. Output selected exact orbit sums in pent.out.
#include <array>
#include <vector>
#include <cstdint>
#include <cstdio>
#include <ctime>
#include <algorithm>
#include <cassert>
#include <cstdlib>
using namespace std;
using L=long long; using I=__int128_t; using U=uint32_t; using W=uint64_t;
constexpr int Q=10626;
constexpr L den=1000000000000000LL;
using V=array<int,5>;
constexpr U P[3]={899999921,899999911,899999801};
constexpr U roots[3]={308218529,695960702,72790690};
using A=array<I,5>;
L mn[Q];
V v[Q];
int ids[21][21][21][21];
int index0(V a){return ids[a[1]][a[2]][a[3]][a[4]];}
int neg[Q];
L gcd0(L a,L b){return b?gcd0(b,a%b):a;}
void init(){
 L fac[21]={1};for(L i=1;i<=20;i++)fac[i]=fac[i-1]*i;
 int k=0;
 for(int a=0;a<=20;a++)for(int b=0;a+b<=20;b++)for(int c=0;a+b+c<=20;c++)for(int e=0;a+b+c+e<=20;e++){
   v[k]={20-a-b-c-e,a,b,c,e};ids[a][b][c][e]=k;
   mn[k]=fac[20];for(int j:v[k]){assert(mn[k]%fac[j]==0);mn[k]/=fac[j];}
   assert(I(mn[k])*(den+10000)<I(P[0])*P[1]*P[2]);k++;
 }
 assert(k==Q);
 for(int i=0;i<Q;i++){
   V w=v[i];reverse(w.begin()+1,w.end());neg[i]=index0(w);
 }
 for(int i=0;i<3;i++){
   U p=P[i],x=roots[i];for(int j=2;j*j<=p;j++)assert(p%j!=0);
   assert(x>1&&x<p&&W(x)*x%p*x%p*x%p*x%p==1);
 }
}
U mul(U a,U b,U p){return W(a)*b%p;}
U power(U a,U n,U p){
 U x=1;while(n){if(n&1)x=mul(x,a,p);a=mul(a,a,p);n>>=1;}return x;
}
U recip(U a,U p){assert(a%p);return power(a,p-2,p);}
using Entry=array<int,22>;
struct Op{
 U r[21][21][21]{};
 vector<Entry> ops;
 Op(int a,int b,U x,U y,U z,U w,U p){
   for(int n=0;n<=20;n++)for(int i=0;i<=n;i++){
      U t[21]={1};
      for(int j=0;j<n;j++)for(int k=j+1;k>=0;k--)
        t[k]=(W(t[k])*(j<i?y:w)+(k?W(t[k-1])*(j<i?x:z):0))%p;
      for(int j=0;j<=n;j++)r[n][j][i]=t[j];
   }
   for(int i=0;i<Q;i++)if(!v[i][a]){
      V s=v[i];int n=s[b];Entry t{};t[0]=n;
      for(int j=0;j<=n;j++){s[a]=j;s[b]=n-j;t[j+1]=index0(s);}
      ops.push_back(t);
   }
 }
 template<U p> void apply(U *a)const{
   static_assert(W(p)*p<UINT64_MAX/21);
   U t[21];
   for(const auto &op:ops){
      int n=op[0];const int *id=&op[1];
      for(int i=0;i<=n;i++)t[i]=a[id[i]];
      for(int j=0;j<=n;j++){
         W s=0;for(int i=0;i<=n;i++)s+=W(t[i])*r[n][j][i];
         a[id[j]]=s%p;
      }
   }
 }
};
// Factor the 5 by 5 transform R_ij = w^(ij) by row elimination.
// If H_1,...,H_l are the row operations in chronological order,
// H_l ... H_1 R=D. Substitute the inverse operations in the
// polynomial first, in chronological order, then apply D.
template<int h>struct Transform{
 static constexpr U p=P[h];vector<Op>ops;U diag[Q];
 Transform(int k){
    U F[5][5];for(int i=0;i<5;i++)for(int j=0;j<5;j++)F[i][j]=power(roots[h],i*j*k,p);
    ops.reserve(20);
    for(int i=0;i<4;i++)for(int j=i+1;j<5;j++){
       // Combine rows i,j. Use a 2 by 2 operation that clears
       // below the pivot and preserves the pivot up to a nonzero scalar.
       U x=F[i][i],y=F[j][i];
       if(!y)continue;
       assert(x);
       U a=1,b=0,c=p-y,d=x;
       U determinant=x;
       U t=recip(determinant,p);
       ops.emplace_back(i,j,mul(d,t,p),mul((p-b)%p,t,p),mul(p-c,t,p),mul(a,t,p),p);
       for(int l=0;l<5;l++){
          U m=F[i][l],n=F[j][l];
          F[i][l]=(W(m)*a+W(n)*b)%p;F[j][l]=(W(m)*c+W(n)*d)%p;
       }
    }
    for(int i=4;i>0;i--)for(int j=i-1;j>=0;j--){
       U s=mul(F[j][i],recip(F[i][i],p),p);
       if(!s)continue;
       ops.emplace_back(j,i,1,s,0,1,p);F[j][i]=0;
    }
    for(int i=0;i<Q;i++){
       U x=1;for(int j=0;j<5;j++)x=mul(x,power(F[j][j],v[i][j],p),p);
       diag[i]=x;
    }
 }
 void solve(const L *f,U*a)const{
    for(int i=0;i<Q;i++)a[i]=f[i]%p;
    for(auto &o:ops)o.template apply<p>(a);
    for(int i=0;i<Q;i++)a[i]=mul(a[i],diag[i],p);
 }
};
U partial[3][Q][5];
template<int h>void solve(const L *f,L mass){
 constexpr U p=P[h];static Transform<h> a(1),b(2);
 U t1[Q],t2[Q],mat[5][5];
 a.solve(f,t1);b.solve(f,t2);
 for(int k=0;k<5;k++)for(int i=0;i<5;i++)
    mat[k][i]=mul(power(roots[h],(5-k)*i,p),recip(5,p),p);
 for(int i=0;i<Q;i++){
    U b0[]={mul(mn[i]%p,mass%p,p),t1[i],t2[i],t2[neg[i]],t1[neg[i]]};
    for(int k=0;k<5;k++){W z=0;
       for(int j=0;j<5;j++)z+=W(mat[k][j])*b0[j];partial[h][i][k]=z%p;
    }
 }
}
I crt(U a,U b,U c){
 static U x=recip(P[0],P[1]),y=recip(W(P[0])*P[1]%P[2],P[2]);
 L ab=a+L(P[0])*mul(x,(b+P[1]-a%P[1])%P[1],P[1]);
 return ab+I(P[0])*P[1]*mul(y,(c+P[2]-ab%P[2])%P[2],P[2]);
}
void print0(FILE*f,I a){
 assert(a>=0);
 if(a>=10)print0(f,a/10);fputc('0'+int(a%10),f);
}
// A directed upper bound on the absolute value via fixed fifth roots.
// The constants are checked independently in pentcheck.py.
const L cs[5]={1000000000,309016994,-809016994,-809016994,309016994};
const L sn[5]={0,951056516,587785252,-587785252,-951056516};
constexpr int M=1000000000;
static A exact[107][Q];
static L totals[Q];
int main(){
 init();
 auto f=fopen("pent.in","r"),g=fopen("pent.out","w");assert(f&&g);
 for(int d=0;d<2;d++){
    int n=d?213:210;
    fill(totals,totals+Q,0);
    for(int t=1;t<=n/2;t++){
       L f0[Q]{},mass=0;int dd,tt,num;
       assert(fscanf(f,"%d%d%d",&dd,&tt,&num)==3&&dd==d&&tt==t&&0<num&&num<=Q);
       for(int j=0;j<num;j++){
          int k;L w;assert(fscanf(f,"%d%lld",&k,&w)==2);
          assert(k>=0&&k<Q&&w>0&&w<=den&&f0[k]==0);
          mass+=f0[k]=w;assert(mass<=den+10000);
       }
       assert(mass>=den-10000);solve<0>(f0,mass);solve<1>(f0,mass);solve<2>(f0,mass);
       for(int i=0;i<Q;i++)if(neg[i]>=i){
          I s=0,x=0,y=0;
          for(int j=0;j<5;j++){
             I a=crt(partial[0][i][j],partial[1][i][j],partial[2][i][j]);
             assert(a<=I(mass)*mn[i]);exact[t][i][j]=a;s+=a;x+=a*cs[j];y+=a*sn[j];
          }
          assert(s==I(mass)*mn[i]);
          L up=((x<0?-x:x)+(y<0?-y:y))/(I(den)*mn[i])+6;
          totals[i]+=up*(t*2==n?1:2);
       }
    }
    int count=0;L mx=0;
    for(int i=0;i<Q;i++)if(neg[i]>=i){
       if(totals[i]<M*9LL/10){mx=max(mx,totals[i]);continue;}
       fprintf(g,"%d %d\n",d,i);count++;
       for(int t=1;t<=n/2;t++){
          for(int j=0;j<5;j++){print0(g,exact[t][i][j]);fputc(j==4?'\n':' ',g);}
       }
    }
    printf("EXACT %d kept %d others <= %lld / %d time %.3f\n",d,count,mx,M,double(clock())/CLOCKS_PER_SEC);fflush(stdout);
 }
 int e;assert(fscanf(f,"%d",&e)==EOF);fclose(f);fclose(g);puts("DONE");
}
