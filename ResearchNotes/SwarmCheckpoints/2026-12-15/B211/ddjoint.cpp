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
    int a[32]{};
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

constexpr U all=(U(1)<<53)-1;constexpr int K=512,E=1<<27;
inline U rot(U x,int a){return ((x<<a)&all)|(x>>(53-a));}
inline U undo(U x,int a){return (x>>a)|((x<<(53-a))&all);}
struct Mask{U m[2][3];};
struct X {int eq,cap;Mask a;}; // cap for phase 1. cap for phase 0 is 4-cap.
X stv[28][K];
int ns[28];U good[28][K][2],labels[64];int nsmax;
inline bool possible(int i){
    int g[32]{};
    for(int j=0;j<ns[i];j++)if(!ins(g,stv[i][j].eq))return true;
    return false;
}
inline bool advance(const X& r,X& u,int i,int bit,int k){
    u=r;u.eq|=bit<<i;
    int n=211/P[i];
    for(int j=1;j<=n;j++){
       int q=h[j]+k;if(q>=53)q-=53;
       int a=bit^__builtin_parity(r.eq&vv[j]);
       int c=a?r.cap:4-r.cap;
       U z=U(1)<<q;auto m=u.a.m[a];
       if(m[c-1]&z)return false;
       if(c>=3)m[2]|=m[1]&z;
       if(c>=2)m[1]|=m[0]&z;
       m[0]|=z;
    }
    return true;
}
long long tests;
void extend(int i){
    if((++tests&16383)==0&&clock()-beg>bound*CLOCKS_PER_SEC){puts("LIMIT");exit(2);}
    if(ns[i]==3){
    int a=0,b=-1,c=-1,n=0;
    for(int j=0;j<3;j++){int q=stv[i][j].eq;a^=q;if(q&E){if(n==0)b=j;else c=j;n++;}}
    assert(!a);
    if(n==2){
       int f=stv[i][b].cap==1,g=stv[i][c].cap==1;
       for(int j=1;j<=211;j++){
          int r=j,u=0,y=0;
          for(int k=0;k<i;k++)while(r%P[k]==0)r/=P[k],u^=1<<k,y+=h[P[k]];
          if(r==1&&__builtin_parity(stv[i][b].eq&u)==f&&__builtin_parity(stv[i][c].eq&u)==g){
              // Only cut columns with at least two placed labels.
              for(int s=0;s<3;s++)if(!(stv[i][s].eq&E))
                if((stv[i][s].a.m[f^g][1]>>(y%53))&1)return;
          }
       }
    }
}
v[i]++;nsmax=max(nsmax,ns[i]);
    if(i==stop){
      if(nres++<5){
        printf("CASE");for(int j=0;j<i;j++)printf(" %d",h[P[j]]);
        printf(" vis %d",ns[i]);for(int j=0;j<ns[i];j++)printf(" %d,%d",stv[i][j].eq,stv[i][j].cap);puts("");fflush(stdout);
      }
      return;
    }
    U a=0,b=0,cc=0;int n=211/P[i];
    for(int j=0;j<ns[i];j++){
       auto &r=stv[i][j];U q0=all,q1=all;
       U m[2]={r.a.m[0][3-r.cap],r.a.m[1][r.cap-1]};
       for(int k=1;k<=n&&(q0|q1);k++){
         int y=__builtin_parity(r.eq&vv[k]);
         q0&=~undo(m[y],h[k]);q1&=~undo(m[1-y],h[k]);
       }
       good[i][j][0]=q0;good[i][j][1]=q1;
       U x=q0|q1;cc|=b&x;b|=a&x;a|=x;
    }
    // Need three projected equations supported by candidates at this new weight.
    if(i>6&&211/P[i]==211/P[i-1])cc&=all<<h[P[i-1]];
    for(;cc;cc&=cc-1){
       int k=h[P[i]]=__builtin_ctzll(cc),u=0;
       for(int j=0;j<ns[i];j++)for(int r=0;r<2;r++)if((good[i][j][r]>>k)&1){
           assert(u<K);
           if(advance(stv[i][j],stv[i+1][u],i,r,k))u++;
       }
       ns[i+1]=u;
       if(u>=3&&possible(i+1))extend(i+1);
    }
}
void beginext(U z,U e){
   nres+=0;int j=0;
   for(int k=0;k<64;k++)labels[k]=0;
   for(int k=0;k<53;k++)for(int j=0;j<c[k];j++)labels[jv[k][j]]|=U(1)<<k;
   for(int type:{0,1})for(U t=type?e:z;t;t&=t-1){
      int d=__builtin_ctzll(t);X &r=stv[6][j++];
      r.eq=type?E+2*(d&31):d;r.cap=type?(d>=32?3:1):2;r.a=Mask{};
      // Exact counts including repeats of a parity vector.
      for(int l=0;l<53;l++){
         int w=0;for(int a=0;a<c[l];a++)w+=__builtin_parity(jv[l][a]&r.eq);
         assert(w<=r.cap && c[l]-w<=4-r.cap);
         for(int k=0;k<w;k++)r.a.m[1][k]|=U(1)<<l;
         for(int k=0;k<c[l]-w;k++)r.a.m[0][k]|=U(1)<<l;
      }
   }
   ns[6]=j;extend(6);
}
void rec(int i,U z,U e){
    calls[i]++;
    if(i==6){
      if(obstruction(z,e))beginext(z,e);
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
    assert(argc==5);lo=atoi(argv[1]);hi=atoi(argv[2]);stop=atoi(argv[3]);bound=atoi(argv[4]);assert(stop>=6&&stop<=27);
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
    for(int i=0;i<=stop;i++)printf("%d %lld %lld %lld\n",i,calls[i],t[i],v[i]);printf("nsmax %d\n",nsmax);
    printf("DONE %d %.3f\n",nres,double(clock()-beg)/CLOCKS_PER_SEC);
}
