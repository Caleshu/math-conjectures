// B0 uniform forces every positive block to fit two slots, both ways.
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
constexpr int P[]={3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr int N=sizeof(P)/sizeof(*P);
int n1,n2,stop,limit,from3,from6;
int s[N],b[N][35],z[212],jv[212];
struct M{U lo,hi;};
inline M rot(M x,int r){return {rot(x.lo,r),rot(x.hi,r)};}
inline bool push(M& a,M b){if((a.hi&b.lo)|(a.lo&b.hi))return false;a.hi|=b.hi|(a.lo&b.lo);a.lo|=b.lo;return true;}
M m[8];
long long steps[N+1],calls[N+1],pairs[N+1],reps[N+1];
int num;
clock_t beg;
U possible(U a){
    U r=0;
    for(;a;a&=a-1){
        int x=__builtin_ctzll(a);M m1=m[1];
        if(push(m1,rot(m[2],x)))r|=bit(x);
    }
    return r;
}

int v[16];U g[53];M rmask[8][53];
inline bool trace(M& z,M b){
 z.lo|=b.lo;z.hi|=b.hi;
 return !((z.hi&m[1].lo)|(z.lo&m[1].hi))&&__builtin_popcountll(z.lo)+__builtin_popcountll(z.hi)<=53;
}
inline bool combine(M& a,M b){return push(a,b)&&!((a.hi&m[1].lo)|(a.lo&m[1].hi));}
bool extend(int k,M z){
    if(k==11)return true;
    for(U w=g[v[k-1]];w;w&=w-1){
        v[k]=__builtin_ctzll(w);
        bool ok=true;
        if(k>=5){
           for(int i=0;i<=k-5;i++){
              int j=0;while(j<5&&v[i+j]==v[k-4+j])j++;
              if(j==5){ok=false;break;}
           }
        }
        if(!ok)continue;
        M Z=z;
        int n=min(k+1,6),y=0;M b={};
        for(int j=0;j<n;j++){
           y+=v[k-j];if(y>=53)y-=53;
           if(!combine(b,rmask[2+j][y])){ok=false;break;}
        }
        if(!ok||!trace(Z,b))continue;
        // A new forward word or a suffix going to a new endpoint.
        for(int l=n;l>=2;l--){
           int a=0;M c={};
           for(int j=0;j<l;j++){
             a+=v[k+1-l+j];if(a>=53)a-=53;
             if(!combine(c,rmask[2+j][a])){ok=false;break;}
           }
           if(!ok||!trace(Z,c)){ok=false;break;}
        }
        if(ok&&extend(k+1,Z))return true;
    }
    return false;
}
U checkPairs(U a,int i){
    U r=0;
    for(U v=a;v;v&=v-1)g[__builtin_ctzll(v)]=0;
    for(U v=a;v;v&=v-1){
        int x=__builtin_ctzll(v);M mx=rot(m[2],x);
        for(U w=v;w;w&=w-1){
            int y=__builtin_ctzll(w);M my=rot(m[2],y);
            M b=rot(m[3],(x+y)%53),u=mx,Z{};
            if(combine(u,b)&&combine(my,b)&&trace(Z,u)&&trace(Z,my)){
                g[x]|=bit(y);g[y]|=bit(x);if(x!=y)r|=bit(x)|bit(y);
            }
        }
    }
    if(i<from6||!r)return r;
    for(int j=2;j<=7;j++)for(int k=0;k<53;k++)rmask[j][k]=rot(m[j],k);
    U out=0;
    for(U w=r;w;w&=w-1){
        int x=v[0]=__builtin_ctzll(w);M mx=rmask[2][x];
        for(U u=g[x]&~bit(x);u;u&=u-1){
            int y=v[1]=__builtin_ctzll(u);M b=rmask[3][(x+y)%53],p=mx,q=rmask[2][y],Z{};
            push(p,b);push(q,b);trace(Z,p);trace(Z,q);
            if(extend(2,Z)){out|=bit(x);break;}
        }
    }
    return out&(out-1)?out:0;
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
    M back[8];copy(m,m+8,back);
    for(int k=i==0?1:(i==1?n1:0);k<(i==0?2:(i==1?n2:53));k++){
        steps[i]++;
        if((steps[i]&262143)==0&&clock()-beg>limit*CLOCKS_PER_SEC){puts("LIMIT");exit(2);}
        int u=0;
        for(;u<s[i];u++){
            int x=b[i][u];U l=bit(z[x]=(z[x/P[i]]+k)%53);
            if(m[0].hi&l)break;
            for(int j=0;j<=jv[x];j++){m[j].hi|=m[j].lo&l;m[j].lo|=l;}
        }
        if(u==s[i]){
            U v=possible(a);
            if(v&(v-1)){
                pairs[i]++;
                if(i>=from3)v=checkPairs(v,i);
                if(v)advance(i+1,v);
            }
        }
        copy(back,back+8,m);
    }
}
int main(int argc,char**argv){
    assert(argc==7);n1=atoi(argv[1]);n2=atoi(argv[2]);stop=atoi(argv[3]);limit=atoi(argv[4]);from3=atoi(argv[5]);from6=atoi(argv[6]);assert(stop<=N);
    for(int x=3;x<=211;x+=2){
        int h=-1,y=x;
        for(int j=0;j<N;j++)while(y%P[j]==0)y/=P[j],h=j;
        if(y!=1)continue;
        assert(h>=0&&s[h]<35);b[h][s[h]++]=x;
        while((x<<(jv[x]+1))<=211)jv[x]++;
    }
    for(int j=0;j<8;j++)m[j].lo=1;
    beg=clock();advance(0,all);
    for(int i=0;i<=stop;i++)printf("%d %lld %lld %lld\n",i,calls[i],steps[i],pairs[i]);
    printf("DONE %.3f\n",double(clock()-beg)/CLOCKS_PER_SEC);
}
