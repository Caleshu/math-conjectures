// A spectral certificate for every choice of discrete logarithm at prime 211.
// Compile with clang++ -O3 -std=c++17 gram.cpp -o gram (signed 128-bit integers).
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cassert>
using namespace std;
using L=int64_t;using I=__int128_t;
constexpr int A=210,B=213,N=A*B,M=N/3,W=128;
constexpr L D=100000000000000LL,RE=99999991120788LL,IM=42140745280LL;
constexpr L ERR=211*100000;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int H[]={1,122,140,81,11,55,118,180,16,36,167,72,114,24,186,200,39,53,87,192,64,78,98,102,105,165,184,20,30,44,61,75,91,96,100,111,132,147,150,157,160,170,174,197,198,208,210};
int a[212],b[212],corr[N],used[B]; L re[M+1],im[M+1],rr[N],ii[N];
struct Weighted{int idx,col,w;};Weighted s[N];
I sq(L v){return I(v)*v;}
int main(){
 static_assert(sizeof(H)==sizeof(P));
 re[0]=D;
 for(int k=0;k<M;k++){
    re[k+1]=(I(re[k])*RE-I(im[k])*IM)/D;
    im[k+1]=(I(re[k])*IM+I(im[k])*RE)/D;
 }
 assert(abs(re[M]-D)<100000 && abs(im[M])<100000);
 int v=1;
 for(int k=0;k<A;k++){a[v]=k;v=(2*v)%211;}
 assert(a[3]==43&&v==1);
 for(int alt=0;alt<=1;alt++){
    fill(used,used+B,0);
    for(int n=1;n<=211;n++){
       int t=n,w=0;
       for(int j=0;j<47;j++)while(t%P[j]==0){t/=P[j];w+=alt&&P[j]==109?202:H[j];}
       assert(t==1);b[n]=w%B;assert(!used[b[n]]);used[b[n]]=1;
    }
    assert(!used[101]&&!used[alt?30:202]);
    for(int i=1;i<A;i++)for(int j=1;j<B;j++){
       int id=i*B+j;
       L r=0,t=0;
       for(int n=1;n<=210;n++){
          int k=(71*i*a[n]+70*j*b[n])%M;r+=re[k];t+=im[k];
       }
       rr[id]=r;ii[id]=t;
    }
    int high=0,worst=-1,which=-1,longest=0;
    for(int h=0;h<A;h++){
       int len=0;
       for(int i=1;i<A;i++)for(int j=1;j<B;j++){
          int k=(71*i*h+70*j*b[211])%M,id=i*B+j;
          L x=max(L(0),abs(rr[id]+re[k])-ERR);
          L y=max(L(0),abs(ii[id]+im[k])-ERR);
          I gap=3*sq(D)-sq(x)-sq(y);if(gap<=0)continue;
          int w=(W*gap+3*sq(D)-1)/(3*sq(D));
          assert(1<=w&&w<=W);s[len++]={id,j,w};
       }
       longest=max(longest,len);assert(len<5000);
       fill(corr,corr+N,0);
       for(int i=0;i<len;i++)for(int j=0;j<len;j++)if(i!=j){
          int r=s[i].idx/B-s[j].idx/B;if(r<0)r+=A;
          int c=s[i].col-s[j].col;if(c<0)c+=B;
          corr[r*B+c]+=s[i].w*s[j].w;
       }
       for(int d=1;d<N;d++)if(corr[d]>high){high=corr[d];worst=h;which=d;}
    }
    printf("alt=%d h=%d diff=(%d,%d) peak=%d/%d largest support=%d\n",alt,worst,which/B,which%B,high,W*W,longest);
    assert(high<50*W*W);
 }
 puts("DONE");
}
