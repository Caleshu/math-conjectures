// Three consecutive temporal equations for one nonlinear prime 5.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <ctime>
using namespace std;
constexpr int p=53,q=61; // 53 has totient 52, 61 has order 52 modulo 53.
struct Mask{int x[p];};
int inv[q],mat[p][p+1];
int mod(int a,int b=q){int t=a%b;return t<0?t+b:t;}
Mask term(int a,int b){Mask h{};h.x[mod(a,p)]++;h.x[mod(b,p)]--;return h;}
Mask prod(const Mask& a,const Mask& b){
    Mask c{};for(int i=0;i<p;i++)if(a.x[i])for(int j=0;j<p;j++)if(b.x[j])c.x[(i+j)%p]+=a.x[i]*b.x[j];
    for(int& k:c.x)k=mod(k);return c;
}
Mask operator-(Mask a,const Mask& b){for(int j=0;j<p;j++)a.x[j]=mod(a.x[j]-b.x[j]);return a;}
bool inverse(const Mask& x,Mask& h){
    for(int i=0;i<p;i++){
        for(int j=0;j<p;j++)mat[i][j]=mod(x.x[(i+p-j)%p]+1);
        mat[i][p]=i==0?1:0;
    }
    for(int j=0;j<p;j++){
        int k=j;while(k<p&&!mat[k][j])k++;
        if(k==p)return false;
        swap(mat[k],mat[j]);int w=inv[mat[j][j]];
        for(int s=j;s<=p;s++)mat[j][s]=mod(w*mat[j][s]);
        for(int i=0;i<p;i++)if(i!=j&&mat[i][j]){
            int u=mat[i][j];for(int s=j;s<=p;s++)mat[i][s]=mod(mat[i][s]-u*mat[j][s]);
        }
    }
    for(int i=0;i<p;i++)h.x[i]=mat[i][p];return true;
}
bool restore(const Mask& a,const Mask& b,int z,int n,Mask& x){
    int t=0,c=mod(n*inv[p]);
    for(int j=0;j<p;j++){
        t+=x.x[j]=mod(a.x[j]+b.x[(j+p-z)%p]+c);
        if(t>n)return false;
    }
    return t==n;
}
void print(const Mask& x){for(int i=0;i<p;i++)for(int k=0;k<x.x[i];k++)printf(" %d",i);}
int ext=0;
bool verifyCore(const Mask& B,const Mask& K,int z){
    for(int k=0;k<p;k++)if(K.x[k]){
        int b=mod(2*k-z,p);if(!B.x[b])continue;
        for(int x=0;x<p;x++)if(K.x[(k+x)%p]&&K.x[(k+2*x)%p]&&K.x[(k+3*x)%p])
        for(int y=0;y<p;y++)if(K.x[(k+y)%p]&&K.x[(k+x+y)%p]){
            Mask w=K;
            for(int v:{0,x,y,2*x,x+y,3*x})w.x[(v+k)%p]--;
            int t=-1;bool good=true;for(int i=0;i<p;i++){if(w.x[i]<0)good=false;if(w.x[i]>0)t=mod(i-k,p);}if(!good||t<0)continue;
            Mask v=B;
            for(int l=1;l<=42;l++)if(l%5){
                int n=l,u=b;
                while(n%2==0)n/=2,u+=x;
                while(n%3==0)n/=3,u+=y;
                while(n%7==0)n/=7,u+=t;
                if(n==1&& --v.x[u%p]<0){good=false;break;}
            }
            if(good)return true;
        }
    }
    return false;
}
int main(){
    for(int i=1;i<q;i++)for(int j=1;j<q;j++)if(i*j%q==1)inv[i]=j;
    int sing=0,ok=0,sk=0,run=0;clock_t tm=clock();
    for(int d=0;d<p;d++)for(int e=0;e<p;e++){
        // normalized speeds 0,1,d,e,f.
        Mask A=term(1,0),B=term(d+1,1),C=term(d,0),D=term(d+e,1);
        Mask det=prod(A,D)-prod(B,C),I{};
        bool nonsing=inverse(det,I);
        sing+=!nonsing;
        for(int f=0;f<p;f++){
            Mask R=term(-8-d,-42-8*d-e),S=term(-8-d,-42*d-8*e-f);
            Mask T=term(1+d,1+d+e),W=term(1+d,d+e+f);
            Mask K0=prod(A,S)-prod(C,R),K1=prod(A,W)-prod(C,T);
            Mask L0=prod(R,D)-prod(S,B),L1=prod(T,D)-prod(W,B);
            if(!nonsing){
                int n=0;for(int z=0;z<p;z++){
                    int i=0;
                    for(;i<p;i++)if(mod(K0.x[i]+K1.x[(i+p-z)%p])||mod(L0.x[i]+L1.x[(i+p-z)%p]))break;
                    if(i==p)n++;
                }
                if(n){sk++;printf("SING d=%d e=%d f=%d zcount=%d\n",d,e,f,n);}
                continue;
            }
            K0=prod(I,K0);K1=prod(I,K1);
            Mask k{},l{};
            for(int z=0;z<p;z++){
                if(!restore(K0,K1,z,7,k))continue;
                run++;
                if(!restore(prod(I,L0),prod(I,L1),z,34,l))continue;
                ok++;if(!verifyCore(l,k,z))continue;ext++;if(ext<10){printf("d=%d e=%d f=%d z=%d K",d,e,f,z);print(k);printf(" B");print(l);puts("");}
            }
        }
    }
    printf("EXT %d\n",ext);printf("DONE singular %d feasible windows %d K %d both %d time %.3f\n",sing,sk,run,ok,double(clock()-tm)/CLOCKS_PER_SEC);
}
