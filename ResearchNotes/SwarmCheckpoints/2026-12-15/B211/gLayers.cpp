// Spectral certificate on the 46 axes below 211. See GramLayers.md.
// clang++ -std=c++17 -O3 gLayers.cpp -o gLayers
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <cassert>
using namespace std;
using L=int64_t;using I=__int128_t;
constexpr int A=210,B=213,N=A*B,M=N/3;
constexpr L D=100000000000000LL,RE=99999991120788LL,IM=42140745280LL;
constexpr L ERR=211*100000;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211};
constexpr int H[]={1,122,140,81,11,55,118,180,16,36,167,72,114,24,186,200,39,53,87,192,64,78,98,102,105,165,184,20,30,44,61,75,91,96,100,111,132,147,150,157,160,170,174,197,198,208,210};
int a[212],b[212],corr[N],used[B]; L re[M+1],im[M+1];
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
    // For the layer S discard 211 from the projected two-coordinate label set.
    // Pick three triples of mandatory nonempty fibers, from the omitted residues.
    int control[2][3]={{162,180,37},{71,169,9}};
    struct Mask{uint64_t x[4]{};void set(int i){x[i/64]|=1ull<<(i%64);}
      Mask operator&(const Mask& b)const{Mask t;for(int j=0;j<4;j++)t.x[j]=x[j]&b.x[j];return t;}
      int n()const{int z=0;for(auto v:x)z+=__builtin_popcountll(v);return z;}
    };
    static bool forbidden[B][A];for(auto &row:forbidden)fill(row,row+A,false);
    for(int i=1;i<=210;i++)for(int j=1;j<=210;j++)
      forbidden[(b[i]-b[j]+B)%B][(a[i]-a[j]+A)%A]=true;
    int holes[]={101,alt?30:202,210};
    Mask options[3][630]{};
    int cnt[3]={};
    for(int j=0;j<3;j++)for(int k:holes){
       int d=(control[alt][j]-k+B)%B;assert(d);
       for(int u=0;u<(j?210:1);u++){
          Mask &cur=options[j][cnt[j]++];
          for(int x=0;x<210;x++)if(!forbidden[d][(u-x+A)%A])cur.set(x);
       }
    }
    int peak=0;
    for(int j=0;j<3;j++)for(int k=0;k<630;k++){
      Mask g=options[0][j]&options[1][k];if(g.n()<=peak)continue;
      for(int r=0;r<630;r++)peak=max(peak,(g&options[2][r]).n());
    }
    assert(peak<=59);assert(b[211]==210);
    printf("alt=%d fiber max=%d\n",alt,peak);
    int len=0;constexpr int F=256;I cost[N]{};
    for(int i=0;i<A;i++)for(int j=0;j<B;j++){
       int id=i*B+j;if(!id)continue;
       L r=0,t=0;
       for(int n=1;n<=210;n++){
          int k=(71*i*a[n]+70*j*b[n])%M;r+=re[k];t+=im[k];
       }
       L x=max(L(0),abs(r)-ERR),y=max(L(0),abs(t)-ERR);
       I S=sq(x)+sq(y);cost[id]=S*(F*F)/sq(D);
       I gap=5*sq(D)-S;if(gap<=0||!i||!j)continue;
       int w=(F*gap+5*sq(D)-1)/(5*sq(D));s[len++]={id,j,w};
    }
    assert(len<5000);
    fill(corr,corr+N,0);
    for(int i=0;i<len;i++)for(int j=0;j<len;j++)if(i!=j){
       int r=s[i].idx/B-s[j].idx/B;if(r<0)r+=A;
       int c=s[i].col-s[j].col;if(c<0)c+=B;
       corr[r*B+c]+=s[i].w*s[j].w;
    }
    L excess=0;
    for(int d=1;d<N;d++){
       I x=corr[d]-32*F*F-cost[d];if(x>0)excess+=x;
    }
    assert(excess<903*F*F);
    printf("support=%d excess=%lld/%d\n",len,(long long)excess,F*F);
 }
 puts("DONE");
}
