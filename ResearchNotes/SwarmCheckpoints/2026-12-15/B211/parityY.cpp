// The even-even labels for the only two surviving nonlinear primes.
#include <cstdio>
#include <cassert>
#include <cstdlib>
#include <array>
#include <ctime>
#include <algorithm>
using namespace std;
using U=unsigned long long;
constexpr int P[]={4,5,7,9,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr U all=(U(1)<<53)-1;
int y[212],block[27][40],n[27];
U mask[212];
int x,o;
clock_t start;long long hits[28],calls;
U rotateMask(U t,int s){return ((t>>s)|(t<<(53-s)))&all;}
void report(const char* tag){
    printf("%s x=%d s=%d time=%.2f count",tag,x,o,double(clock()-start)/CLOCKS_PER_SEC);
    for(int i=1;i<=27;i++)printf(" %d:%lld",P[i-1],hits[i]);puts("");fflush(stdout);
}
void placeLabels(int i,U lo,U hi){
    ++hits[i];
    if(i==27){
        report("PICK");for(int p:P)printf(" %d",y[p]);puts("");fflush(stdout);exit(1);
    }
    int p=P[i];U m=i?all:1ull<<((2*x-1)%53);
    for(int j=0;j<n[i]&&m;j++){
        int t=block[i][j];if((t/p)%p)m&=rotateMask(mask[t]&~(t<=105?lo:hi),y[t/p]);
    }
    if(i>=7&&n[i]==n[i-1]){
        bool same=true;for(int j=0;j<n[i];j++){
            int t=block[i][j],r=block[i-1][j];
            same&=t/p==r/P[i-1]&&((t<=105)==(r<=105))&&mask[t]==mask[r];
        }
        if(same)m&=~((1ull<<y[P[i-1]])-1);
    }
    while(m){
        if((++calls&1048575)==0&&(clock()-start)>12*CLOCKS_PER_SEC){report("LIMIT");exit(2);}
        int w=__builtin_ctzll(m);m&=m-1;U a=lo,b=hi;
        int j=0;
        for(;j<n[i];j++){
            int t=block[i][j];int h=y[t]=(w+y[t/p])%53;U g=1ull<<h;
            U& r=t<=105?a:b;
            if((g&r)||!(g&mask[t]))break;
            r|=g;
        }
        if(j==n[i]) placeLabels(i+1,a,b);
    }
}
int main(){
    int cnt[4]{};cnt[0]++;
    for(int t=2;t<=211;t++){
        int v=t,u=-1;for(int i=0;i<27;i++)while(v%P[i]==0){v/=P[i];u=i;}
        if(v==1){block[u][n[u]++]=t;cnt[(t>35)+(t>70)+(t>105)]++;}
        else if(t>=107&&v==t&&none_of(P,P+27,[t](int p){return t%p==0;})&&t%2&&t%3)cnt[3]++;
    }
    printf("counts %d %d %d %d\n",cnt[0],cnt[1],cnt[2],cnt[3]);
    assert(cnt[0]==17&&cnt[1]==18&&cnt[2]==18&&cnt[3]==53);
    start=clock();
    for(x=18;x<=36;x++)for(o=0;o<=16;o++){
        U I=rotateMask((1ull<<17)-1,o),L=rotateMask((1ull<<18)-1,(54+o-x)%53);
        assert(!(I&L)&&I&1);
        for(int t=1;t<=211;t++)mask[t]=t<=35?I:t<=70?all^I^L:t<=105?L:all;
        placeLabels(0,1,0);
    }
    report("DONE");
}
