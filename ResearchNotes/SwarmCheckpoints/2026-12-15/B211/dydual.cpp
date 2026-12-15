// Binary characters that have constant sums on each four-element list.
#include <algorithm>
#include <array>
#include <cstdio>
#include <ctime>
#include <cstdint>
#include <cstdlib>
#include <cassert>
using namespace std;
using U=uint64_t;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
int h[212],c[53],jv[53][4],b[27][40],s[27],vv[212];
U zbad[64][64],ebad[64][64];int stop,bound,lo,hi,nres;
long long calls[28],u[28],v[28],t[28],cnt[28][4];clock_t beg;
inline bool ins(int *basis,int x){
    x=2*x+1;
    while(x>1){
        int k=31-__builtin_clz(x);
        if(!basis[k]){basis[k]=x;return true;}
        x^=basis[k];
    }
    return !x;
}
inline bool obstruction(U z,U e){
    int a[16]{};
    for(;z;z&=z-1)if(!ins(a,__builtin_ctzll(z)))return true;
    for(;e;e&=e-1)if(!ins(a,64+2*(__builtin_ctzll(e)&31)))return true;
    return false;
}
inline bool add(int x,U& z,U& e){
    int l=h[x],k=c[l],w=vv[x];if(k==4)return false;
    int* r=jv[l];
    if(k>=1&&e)e&=~ebad[r[0]][w];
    if(k>=2){
       if(e)e&=~ebad[r[1]][w];
       z&=~zbad[r[0]^r[1]][r[0]^w];
       if(!z)return false;
       if(k==3){
           z&=~(zbad[r[0]^r[2]][r[0]^w]|zbad[r[1]^r[2]][r[1]^w]);
           if(!z)return false;
           if(e){
              e&=~ebad[r[2]][w];
              // If four same-color cases, some pair is in the minority
              // upon reversing the orientation.
              U f=ebad[r[0]][w];f=(f<<32)|(f>>32);
              U g=ebad[r[1]][r[2]];g=(g<<32)|(g>>32);
              e&=~(f&g);
           }
       }
    }
    r[k]=w;c[l]++;return true;
}
void rec(int i,U z,U e){
    calls[i]++;
    if(i==stop){
      u[i]++;
      if(obstruction(z,e)){
        if(nres++<16){
        printf("CASE");for(int j=0;j<i;j++)printf(" %d",h[P[j]]);
        printf(" Z");for(U a=z;a;a&=a-1)printf(" %d",__builtin_ctzll(a));
        printf(" E");for(U a=e;a;a&=a-1)printf(" %d",__builtin_ctzll(a));puts("");}
      }
      return;
    }
    for(int a=i==0?1:(i==1?lo:0);a<(i==0?2:(i==1?hi:53));a++){
       if((++t[i]&1048575)==0&&clock()-beg>bound*CLOCKS_PER_SEC){puts("LIMIT");exit(2);}
       U f=z,g=e;int j=0;
       for(;j<s[i];j++){
          int x=b[i][j];int l=h[x/P[i]]+a;if(l>=53)l-=53;h[x]=l;
          if(!add(x,f,g))break;
       }
       if(j==s[i])rec(i+1,f,g);
       while(j>0)c[h[b[i][--j]]]--;
    }
}
int main(int argc,char**argv){
    assert(argc==5);lo=atoi(argv[1]);hi=atoi(argv[2]);stop=atoi(argv[3]);bound=atoi(argv[4]);assert(stop==6);
    for(int a=0;a<64;a++)for(int b=0;b<64;b++)for(int m=0;m<64;m++){
       int v=2*(m&31),sgn=m/32;
       if(!__builtin_parity(m&a)&&!__builtin_parity(m&b))zbad[a][b]|=U(1)<<m;
       if(__builtin_parity(v&a)!=sgn&&__builtin_parity(v&b)!=sgn)ebad[a][b]|=U(1)<<m;
    }
    for(int x=2;x<=211;x++){
       int l=-1,y=x;
       for(int i=0;i<6;i++)while(y%P[i]==0){vv[x]^=1<<i;l=i;y/=P[i];}
       if(y==1){assert(s[l]<40);b[l][s[l]++]=x;}
    }
    c[0]=1;beg=clock();rec(0,~U(0),~U(0));
    for(int i=0;i<=6;i++)printf("%d %lld %lld\n",i,calls[i],t[i]);
    printf("DONE %d %.3f\n",nres,double(clock()-beg)/CLOCKS_PER_SEC);
}
