// Searches odd-prime weights when B0 and B1 are both uniform.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <ctime>
using namespace std;
using U=uint64_t;
constexpr U all=(U(1)<<53)-1;
inline U rot(U x,int a){return ((x<<a)&all)|(x>>(53-a));}
inline U bit(int x){return U(1)<<x;}
constexpr int P[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47};
constexpr int N=sizeof(P)/sizeof(*P);
int n1,n2,stop,limit;
int s[N],b[N][35],z[212],jv[212];
U m[8][2];
int cnt[8][53];
long long steps[N+1],calls[N+1],pairs[N+1];
int num;
clock_t beg;
U possible(U a){
    if(!m[3][0])return a;
    U r=0;
    for(;a;a&=a-1){
        int x=__builtin_ctzll(a);
        if(!(m[2][0]&rot(m[3][0],x)))r|=bit(x);
    }
    return r;
}
U checkPairs(U a){
    U r=0;
    for(U v=a;v;v&=v-1){
        int x=__builtin_ctzll(v);U mx=m[2][0]|rot(m[3][0],x);
        for(U w=v&(v-1);w;w&=w-1){
            int y=__builtin_ctzll(w);U my=m[2][0]|rot(m[3][0],y);
            U m4=rot(m[4][0],(x+y)%53);
            if(!((mx|my)&m4))r|=bit(x)|bit(y);
        }
    }
    return r;
}
void advance(int i,U a){
    calls[i]++;
    if(i==stop){
        if(num++<12){
            printf("CASE ");
            for(int t=0;t<i;t++)printf("%d ",z[P[t]]);
            printf("A");for(U r=a;r;r&=r-1)printf(" %d",__builtin_ctzll(r));puts("");
        }
        return;
    }
    for(int k=i==0?1:(i==1?n1:0);k<(i==0?2:(i==1?n2:53));k++){
        steps[i]++;
        if((steps[i]&1048575)==0&&clock()-beg>limit*CLOCKS_PER_SEC){puts("LIMIT");exit(2);}
        int u=0;
        for(;u<s[i];u++){
            int x=b[i][u];int l=z[x]=(z[x/P[i]]+k)%53;
            if(cnt[0][l]>=2||(x<=105&&cnt[1][l]))break;
            for(int j=0;j<=jv[x];j++)m[j][cnt[j][l]++]|=bit(l);
        }
        if(u==s[i]){
            U v=possible(a);
            if(v&(v-1)){
                pairs[i]++;
                if(i>=3)v=checkPairs(v);
                if(v)advance(i+1,v);
            }
        }
        while(u--){
            int x=b[i][u];int l=z[x];
            for(int j=0;j<=jv[x];j++)m[j][--cnt[j][l]]&=~bit(l);
        }
    }
}
int main(int argc,char**argv){
    assert(argc==5);n1=atoi(argv[1]);n2=atoi(argv[2]);stop=atoi(argv[3]);limit=atoi(argv[4]);assert(stop<=N);
    for(int x=3;x<=211;x+=2){
        int h=-1,y=x;
        for(int j=0;j<N;j++)while(y%P[j]==0)y/=P[j],h=j;
        if(y!=1)continue;
        assert(h>=0&&s[h]<35);b[h][s[h]++]=x;
        while((x<<(jv[x]+1))<=211)jv[x]++;
    }
    for(int j=0;j<8;j++){m[j][0]=1;cnt[j][0]=1;}
    beg=clock();advance(0,all);
    for(int i=0;i<=stop;i++)printf("%d %lld %lld %lld\n",i,calls[i],steps[i],pairs[i]);
    printf("DONE %.3f\n",double(clock()-beg)/CLOCKS_PER_SEC);
}
