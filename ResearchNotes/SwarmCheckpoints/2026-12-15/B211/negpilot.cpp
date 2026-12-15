// Test one tempting but uncertified shortcut for the binary-completion proof.
#include <cstdio>
#include <cassert>
#include <cmath>
#include <random>
#include <ctime>
using namespace std;
constexpr int P[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
struct Term{int x,c;};Term b[26][80];int s[26],z[212],w[212],h[53],best=256;
int loss,sig[26],val[26];
inline void moveat(int i,int j,int q){
 int d=(j-val[i]+53)%53,k=q*sig[i];sig[i]=q;val[i]=j;
 for(int t=0;t<s[i];t++){
   auto [a,n]=b[i][t];int v=z[a],u=w[a];
   loss-=abs(h[v]-2);h[v]-=u;loss+=abs(h[v]-2);
   v=z[a]=(v+d*n)%53;u=w[a]=n&1?u*k:u;
   loss-=abs(h[v]-2);h[v]+=u;loss+=abs(h[v]-2);
 }
}
int main(){
 for(int n=1;n<=211;n++){
   int m=n;while(m%2==0)m/=2;
   for(int p:P)while(m%p==0)m/=p;
   if(m!=1)continue;
   w[n]=1;h[0]++;
   for(int j=0;j<26;j++){
     int k=0,m=n;while(m%P[j]==0)m/=P[j],k++;
     if(k){assert(s[j]<80);b[j][s[j]++]={n,k};}
   }
 }
 for(int j=0;j<26;j++)sig[j]=1;for(int v:h)loss+=abs(v-2);
 mt19937 gen(413);auto rnd=[&](){return gen()/4294967296.;};
 clock_t beg=clock();
 for(int c=0;c<400;c++){
    for(int j=0;j<26;j++)moveat(j,j?gen()%53:1,gen()%12?1:-1);
    for(int t=0;t<100000;t++){
       int j=gen()%26,o=loss,a=val[j],q=sig[j];
       moveat(j,j?gen()%53:1,gen()%3?q:-q);
       double T=2.0*(1-t/100000.)+0.01;
       if(loss>o&&rnd()>=exp((o-loss)/T))moveat(j,a,q);
       if(loss<best){best=loss;
           if(best<=21){
             printf("LOSS %d\n",best);for(int i=0;i<26;i++)printf(" %d,%d",val[i],sig[i]);puts("");
             return 0;
           }
       }
    }
    if(clock()-beg>5*CLOCKS_PER_SEC)break;
 }
 printf("BEST %d\n",best);
}
