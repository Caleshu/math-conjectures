// Dyadic phases 0,u,2u on four-element columns. One phase is repeated twice.
#include <cassert>
#include <cstdio>
#include <ctime>
#include <cstdlib>
#include <algorithm>
#include <array>
using namespace std;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
using U=unsigned long long;
constexpr U all=(U(1)<<53)-1;
struct X{U v[3],w;};
int y[212],z[212],block[27][40],n[27];
int k,r,K,T,secs,cut,print;
long long hits[28],tests;
clock_t start;
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(const char* tag){
    printf("%s k=%d r=%d time=%.3f count",tag,k,r,elapsed());
    for(int i=6;i<=T;i++)printf(" %d:%lld",P[i-1],hits[i]);puts("");fflush(stdout);
}
U ro(U x,int w){return ((x>>w)|(x<<(53-w)))&all;}
void search(int i,const X& a){
    hits[i]++;
    if(i==T){
        if(print-- >0){printf("PICK %d %d",k,r);for(int j=0;j<i;j++)printf(" %d.%d",z[P[j]],y[P[j]]);puts("");fflush(stdout);}
        if(cut&&hits[i]>=cut)return;
        return;
    }
    int p=P[i];
    for(int h=i<6?(k>>i&1):0;h<=(i<6?(k>>i&1):2);h++){
        U m=i?all:2;
        for(int j=0;j<n[i]&&m;j++){
            int q=block[i][j],t=q/p;
            int b=z[q]=h+z[t];
            if(b>2){m=0;break;}
            if(t%p) m&=~ro(b==r?a.w:a.v[b],y[t]);
        }
        if(i>=7&&211/P[i]==211/P[i-1]){
            if(z[P[i-1]]>h) continue;
            if(z[P[i-1]]==h) m&=~((1ull<<y[P[i-1]])-1);
        }
        while(m){
            if((++tests&1048575)==0&&elapsed()>secs){report("LIMIT");exit(2);}
            int w=__builtin_ctzll(m);m&=m-1;
            X b=a;int j=0;
            for(;j<n[i];j++){
                int q=block[i][j],t=q/p,u=z[q];
                int l=y[q]=(w+y[t])%53;U g=U(1)<<l;
                if(b.v[u]&g){if(u!=r||(b.w&g))break;b.w|=g;}
                b.v[u]|=g;
            }
            if(j==n[i]) search(i+1,b);
            if(cut&&hits[T]>=cut)return;
        }
    }
}
int main(int argc,char**argv){
    assert(argc==5);T=atoi(argv[1]);secs=atoi(argv[2]);cut=atoi(argv[3]);
    assert(T>=6&&T<=27);
    for(int t=2;t<=211;t++){
        int v=t,u=-1;
        for(int i=0;i<27;i++)while(v%P[i]==0){v/=P[i];u=i;}
        if(v==1)block[u][n[u]++]=t;
    }
    start=clock();
    for(r=0;r<3;r++)for(k=8;k<64;k+=8){
        print=atoi(argv[4]);fill(hits,hits+28,0);
        search(0,X{{1,0,0},0});report(cut&&hits[T]>=cut?"CUT":"DONE");
    }
}
