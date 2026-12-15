#include <algorithm>
#include <cassert>
#include <cstdio>
using namespace std;
using U=unsigned;
constexpr U q=64661,root=36481;
U iv[q];
int mod(int x){int t=x%53;return t<0?t+53:t;}
U mul(U x,U y){return x*y%q;}
U sub(U x,U y){return (x+q-y)%q;}
U add(U x,U y){return (x+y)%q;}
U power(U x,U t){U s=1;for(;t;t--)s=mul(s,x);return s;}
void prep(){iv[1]=1;for(U i=2;i<q;i++)iv[i]=q-mul(q/i,iv[q%i]);}
struct Eval{U w[53];void init(U x){w[0]=1;for(U i=1;i<53;i++)w[i]=mul(w[i-1],x);}};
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
};
Eval W[53];
bool core(const int cnt[5][53]){
    for(int a=0;a<53;a++)if(cnt[4][a])for(int d=1;d<53;d++)if(cnt[4][(a+d)%53])
    for(int c=0;c<53;c++)if(cnt[3][c]){
        int tmp[53];copy(cnt[3],cnt[3]+53,tmp);
        if(--tmp[c]<0||--tmp[(c+d)%53]<0||--tmp[(c+2*d)%53]<0)continue;
        int u[2],idx=0;
        for(int j=0;j<53;j++)for(int i=0;i<tmp[j];i++)u[idx++]=mod(j-c);
        assert(idx==2);
        for(int t=0;t<2;t++){
            bool ok=true;
            for(int l=1;l<=2&&ok;l++){
                copy(cnt[l],cnt[l]+53,tmp);int offset=mod(a+(4-l)*(c-a));
                for(int n=1;n<=(l==1?70:23);n++){
                    int m=n,v=offset;
                    while(m%2==0)m/=2,v+=d;
                    while(m%5==0)m/=5,v+=u[t];
                    while(m%7==0)m/=7,v+=u[1-t];
                    if(m==1&&--tmp[v%53]<0){ok=false;break;}
                }
            }
            if(ok)return true;
        }
    }
    return false;
}
int inspect(const Row& a){int cnt[5][53]{};

    U freq[5][53]={{0},{47},{16},{5},{2}};
    int m=5,missing=0,first=0;
    for(int k=1;k<53;k++){
        System s;if(!s.solve(a,W[k].w))return 0;
        m=min(m,s.rank);
        if(s.rank!=5){missing++;continue;}
        if(!first)first=k;
        for(int j=1;j<=4;j++)freq[j][k]=s.M[s.where[j]][5];
    }
    if(missing)return first?2:1;
    for(int j=4;j>0;j--){
        int sum=0;
        for(int b=0;b<53;b++){
            U z=0;
            for(int k=0;k<53;k++)z=add(z,mul(freq[j][k],W[k].w[(53-b)%53]));
            sum+=(cnt[j][b]=mul(z,iv[53]));
            if(sum>int(freq[j][0]))return 0;
        }
        if(sum!=int(freq[j][0]))return 0;
    }
    return core(cnt)?3:0;
}
int main(int argc,char**argv){
    assert(argc==3);prep();
    for(int k=0;k<53;k++)W[k].init(power(root,k));
    FILE *f=fopen(argv[1],"rb"),*out=fopen(argv[2],"wb");assert(f&&out);
    unsigned char v[8];Row a{};a[1]=1;
    long long total=0,kept=0,st[4]{};
    while(fread(v,1,8,f)==8){
        total++;for(int i=0;i<6;i++)a[i+2]=v[i];
        int z=inspect(a);st[z]++;
        if(z){++kept;assert(fwrite(v,1,8,out)==8);}
    }
    assert(feof(f));fclose(f);assert(fclose(out)==0);
    printf("DONE total %lld kept %lld stages %lld %lld %lld %lld\n",total,kept,st[0],st[1],st[2],st[3]);
}
