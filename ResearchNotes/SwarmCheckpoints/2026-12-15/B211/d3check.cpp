#define main firstMain
#include "d3fixed.cpp"
#undef main
#include <array>
#include <set>
#include <map>
using Row=array<int,8>;
struct System{
    U M[5][6];
    int where[5],rank;
    U* w;
    bool solve(const Row& a, U* W){
        w=W;
        for(int i=0;i<5;i++){
            U z=1;M[i][0]=z;
            for(int j=1;j<=4;j++)M[i][j]=z=mul(z,W[a[i+j-1]]);
            M[i][5]=sub(0,W[mod(-70*a[i]-23*a[i+1]-7*a[i+2]-2*a[i+3])]);
        }
        fill(where,where+5,-1);rank=0;
        for(int j=0;j<=4;j++){
            int r=rank;while(r<5&&!M[r][j])r++;if(r==5)continue;
            if(r!=rank)swap(M[r],M[rank]);int t=rank++;
            where[j]=t;U u=iv[M[t][j]];
            for(int i=j;i<=5;i++)M[t][i]=mul(M[t][i],u);
            for(int k=0;k<5;k++)if(k!=t&&M[k][j]){
                U b=M[k][j];for(int i=j;i<=5;i++)M[k][i]=sub(M[k][i],mul(b,M[t][i]));
            }
        }
        for(int r=rank;r<5;r++)if(M[r][5])return false;
        return true;
    }
    bool check(const int y[5]){
        for(int j=0;j<5;j++)if(where[j]==-1&&y[j]<0)return true;
        for(int j=0;j<5;j++)if(where[j]>=0&&y[j]>=0){
            int r=where[j];U z=M[r][5];
            for(int k=j+1;k<5;k++)if(where[k]<0)z=sub(z,mul(M[r][k],y[k]));
            if(z!=U(y[j]))return false;
        }
        return true;
    }
} S[4];
long long total,kept,st[5];
U P4[4];
int valid(const Row& a,int x,int y){
    if(x==y&&x!=255)return 0; // y(2) cannot vanish
    for(int i=0;i<4;i++)if(!S[i].solve(a,E[i].w))return 0;
    if(x==255){for(int i=0;i<4;i++)assert(S[i].rank<5);return 1;}
    int base=-1;
    for(int i=0;i<4;i++){
        auto& s=S[i];P4[i]=add(s.w[x],s.w[y]);
        int w[5]={-1,-1,-1,-1,int(P4[i])};
        if(!s.check(w))return 0;
        if(base<0&&s.where[3]>=0)base=i;
    }
    if(base<0)return 2;
    auto& b=S[base];int r=b.where[3];
    U Z=sub(b.M[r][5],mul(b.M[r][4],P4[base]));
    int d=mod(x-y); // sign immaterial, re-index triple
    U t=add(1,add(b.w[d],b.w[(2*d)%53]));
    for(int m=0;m<53;m++){
        U pair=pairid[sub(Z,mul(t,b.w[m]))];
        if(!pair)continue;
        int s=(pair-1)/53,v=(pair-1)%53;
        while(s%(base+1))s+=53;while(v%(base+1))v+=53;
        s/=base+1;v/=base+1;
        bool good=true;
        for(int i=0;i<4;i++){
            U* w=S[i].w;
            U z=add(add(w[m],add(w[(m+d)%53],w[(m+2*d)%53])),add(w[s],w[v]));
            int u[5]={-1,-1,-1,int(z),int(P4[i])};
            if(!S[i].check(u)){good=false;break;}
        }
        if(good)return 3;
    }
    return 0;
}
int main(int argc,char**argv){
    assert(argc==3);prep();
    FILE *f=fopen(argv[1],"rb"),*out=fopen(argv[2],"wb");assert(f&&out);
    unsigned char v[8];Row a{};a[1]=1;
    long long by[53]{};
    while(fread(v,1,8,f)==8){
        ++total;for(int i=0;i<6;i++)a[i+2]=v[i];
        int z=valid(a,v[6],v[7]);st[z]++;
        if(z){++kept;by[v[0]]++;assert(fwrite(v,1,8,out)==8);}
    }
    assert(feof(f));fclose(f);assert(fclose(out)==0);
    printf("DONE total %lld kept %lld stages %lld %lld %lld %lld\n",total,kept,st[0],st[1],st[2],st[3]);
    for(int i=0;i<53;i++)printf(" %d:%lld",i,by[i]);puts("");
}
