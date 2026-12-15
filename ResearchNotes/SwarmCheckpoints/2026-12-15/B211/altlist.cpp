// Linear schedules alternating at 2. p=53; the two steps differ by 1.
#include <cstdio>
#include <cassert>
#include <cstdlib>
#include <ctime>
#include <algorithm>
#include <array>
#include <cstdint>
using namespace std;
using U=uint64_t;
constexpr int Q[]={4,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr U all=(1ull<<53)-1;
U bit(int i){return 1ull<<i;}
U roll(U f,int d){return ((f>>d)|(f<<(53-d)))&all;}
struct State{U lo,du,used,two,three,start;};
int y[212],b[27][35],cnt[27],prevn[212];
int lo,hi,seconds,stop,A;
U mi[53],mj[53];
long long hits[28],runs[28],trials,starts;
clock_t began;
void report(const char* t){
    printf("%s %d %d p4=%d time %.2f trials %lld starts %lld",t,lo,hi,y[4],double(clock()-began)/CLOCKS_PER_SEC,trials,starts);
    for(int i=0;i<=stop;i++)printf(" %d:%lld/%lld",i?Q[i-1]:1,hits[i],runs[i]);puts("");fflush(stdout);
}

using Vec=array<long long,8>;
Vec T[212],N[212];
long long pass=0,rg[9]{},high=0;
struct Lat{
    Vec M[8]{};
    int rank=0;
    void insert(Vec v){
        for(int j=6;j>=0;j--){
            while(v[j]){
                if(v[j]<0)for(int l=0;l<=j;l++)v[l]=-v[l];
                if(!M[j][j]){M[j]=v;rank++;return;}
                if(v[j]<M[j][j])swap(v,M[j]);
                long long d=v[j]/M[j][j];
                for(int l=0;l<=j;l++){v[l]-=d*M[j][l];assert(-100000000<=v[l]&&v[l]<=100000000);}
            }
        }
    }
    void normal(Vec& v){
        for(int j=6;j>=0;j--){
            if(v[j]&&M[j][j]){
                long long d=v[j]/M[j][j];if(v[j]%M[j][j]<0)--d;
                for(int l=0;l<=j;l++){v[l]-=d*M[j][l];assert(-100000000<=v[l]&&v[l]<=100000000);}
            }
        }
    }
};
void rankTest(int o){
    int t0=0,j0=0;Lat L;
    for(int j=-1;j<6;j++){
        for(int k=0;k<(j<0?1:cnt[j]);k++){
            int n=j<0?1:b[j][k];if(n>105)break;
            int h=(53+y[n]-o)%53;if(h<17)continue;
            if(!t0){t0=n;j0=h;continue;}
            Vec v=T[n];v[0]=j0-h;
            for(int l=1;l<=6;l++)v[l]-=T[t0][l];
            L.insert(v);
            if(L.rank==7){
                long long width=1;for(int l=0;l<=6&&width<61;l++)width*=L.M[l][l];
                if(width<61)return;
            }
        }
    }
    ++rg[L.rank];
    int ls[53]{};
    for(int j=-1;j<6;j++){
        for(int k=0;k<(j<0?1:cnt[j]);k++){
            int n=j<0?1:b[j][k];int yy=y[n];
            Vec z=T[n];L.normal(z);N[n]=z;
            for(int m=ls[yy];m;m=prevn[m])if(z==N[m])return;
            prevn[n]=ls[yy];ls[yy]=n;
        }
    }
    if(++pass){assert(pass<=1000);}if(true){printf("CORE %d",o);for(int j=0;j<6;j++)printf(" %d",y[Q[j]]);printf(" rank=%d\n",L.rank);fflush(stdout);}
}
void rec(int i,const State& s){
    hits[i]++;
    if(i==stop){starts+=__builtin_popcountll(s.start);for(U h=s.start;h;h&=h-1)rankTest(__builtin_ctzll(h));return;}
    int p=Q[i];
    U m=i?all:((1ull<<hi)-(1ull<<lo));
    U forb=0,ub=0;
    int line=__builtin_ctzll(s.start);
    bool unique=(s.start&(s.start-1))==0;
    if(unique){
        U I=roll((1ull<<17)-1,53-line),J=roll((1ull<<18)-1,(106-line-A)%53);
        forb=s.du|(s.lo&~I);ub=s.three|(s.two&J);
    }else{forb=s.du;ub=s.three;}
    for(int j=0;j<cnt[i]&&m;j++){
        int n=b[i][j],k=n/p;
        if(k%p)m&=~roll(n<=105?ub|forb:ub,y[k]);
    }
    while(m){
        ++runs[i];if((++trials&1048575)==0&&clock()-began>seconds*CLOCKS_PER_SEC){report("LIMIT");exit(2);}
        int z=__builtin_ctzll(m);m&=m-1;
        if(i==0){
            A=(z+52)*27%53;
            for(int t=0;t<53;t++)mj[t]=~roll((1ull<<18)-1,(106-t+A+17)%53);
        }
        State u=s;int j=0;
        for(;j<cnt[i];j++){
            int n=b[i][j],w=y[n]=(z+y[n/p])%53;U f=bit(w);
            if(n<=105){
                if(u.du&f)break;
                if(u.lo&f){u.du|=f;u.start&=mi[w];if(!u.start)break;}
                u.lo|=f;
            }
            if(u.three&f)break;
            if(u.two&f){u.three|=f;u.start&=mj[w];if(!u.start)break;}
            if(u.used&f)u.two|=f;
            u.used|=f;
        }
        if(j==cnt[i])rec(i+1,u);
    }
}
int main(int argc,char**argv){
    assert(argc==5);lo=atoi(argv[1]);hi=atoi(argv[2]);stop=atoi(argv[3]);seconds=atoi(argv[4]);
    for(int t=0;t<53;t++)mi[t]=roll((1ull<<17)-1,(106-t+16)%53);
    for(int n=2;n<=211;n++){
        int u=n,k=-1;
        for(int j=0;j<27;j++)while(u%Q[j]==0)u/=Q[j],k=j;
        if(u==1){assert(cnt[k]<35);b[k][cnt[k]++]=n;}
    }
    for(int j=0;j<6;j++)for(int k=0;k<cnt[j];k++){int n=b[j][k];T[n]=T[n/Q[j]];T[n][j+1]++;}
    began=clock();rec(0,{1,0,1,0,0,all});report("DONE");printf("pass %lld hist",pass);for(auto h:rg)printf(" %lld",h);puts("");
}
