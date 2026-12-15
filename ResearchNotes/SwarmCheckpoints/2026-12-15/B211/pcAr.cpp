#include <algorithm>
#include <iostream>
#include <string>
#include <sstream>
#include <cassert>
#include <cstdio>
#include <ctime>
using namespace std;
constexpr int P[]={0,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
int v[9],n,m[9],q[9][53],h[212],b[27][40],s[27],D[9][53],H[9][53],A,C,stop;
long long cnt[28],cc;
clock_t tm0;
int mod(int x){int t=x%53;return t<0?t+53:t;}
void searchLabels(int i){
    cnt[i]++;
    if(i==stop)return;
    int p=i?P[i]:1<<n;
    for(int a=i?0:A;a<(i?53:A+1);a++){
        bool ok=true;
        for(int j=0;j<s[i];j++){
            int x=b[i][j],w=h[x]=(a+h[x/p])%53;
            for(int k=0;k<n&&(x<<k)<=211;k++)if(++H[k][w]>D[k][w])ok=false;
        }
        if(ok)searchLabels(i+1);
        for(int j=0;j<s[i];j++){
            int x=b[i][j];
            for(int k=0;k<n&&(x<<k)<=211;k++)H[k][h[x]]--;
        }
        if((++cc&1048575)==0&&clock()-tm0>12*CLOCKS_PER_SEC){puts("LIMIT");exit(2);}
    }
}
int main(int argc,char** argv){
    assert(argc==2);stop=atoi(argv[1]);string line;tm0=clock();
    while(getline(cin,line)){
        if(line.rfind("CASE 2 ",0)!=0)continue;
        istringstream z(line.substr(7));n=0;while(z>>v[n])n++;
        assert(3<=n&&n<=8);
        fill(m,m+9,0);for(int j=0;j<=7;j++)m[j%n]+=(211>>j)-(211>>(j+1));
        for(int k=1;k<n;k++){
            getline(cin,line);istringstream a(line);
            string name;int j; a>>name>>j;assert(name=="mask"&&k==j);
            fill(q[k],q[k]+53,0);
            int l=0,w;while(a>>w){q[k][w]++;l++;}assert(l==m[k]);
        }
        int r=0,f=0,off=0;
        fill(q[0],q[0]+53,4);
        for(int k=1;k<n;k++){
            r=mod(r+v[k-1]);f-=r*m[k];
            for(int j=0;j<53;j++)q[0][(j+r)%53]-=q[k][j];
        }
        q[0][mod(f)]--;for(int i=0;i<n;i++)off+=v[i];
        fill(s,s+27,0);
        for(int x=2;x<=211;x++){
            int t=x,j=-1;
            for(int i=0;i<27;i++){int p=i?P[i]:1<<n;while(t%p==0)t/=p,j=i;}
            if(t==1){assert(s[j]<40);b[j][s[j]++]=x;}
        }
        fill(cnt,cnt+28,0);
        for(int a=0;a<53;a++){
            A=mod(a*n+off);
            for(C=0;C<53;C++){
                bool ok=true;
                for(int k=0;k<n;k++){
                    for(int j=0;j<53;j++){
                        int val=D[k][j]=q[k][mod(j+C+a*k)];
                        if(val<0||(k&&D[k-1][j]<val))ok=false;
                    }
                    H[k][0]=1;if(!D[k][0])ok=false;
                }
                if(ok)searchLabels(0);
            }
        }
        printf("RESULT ");for(int j=0;j<n;j++)printf("%d",v[j]);for(int i=0;i<=stop;i++)printf(" %lld",cnt[i]);puts("");fflush(stdout);
    }
    printf("DONE %.3f\n",double(clock()-tm0)/CLOCKS_PER_SEC);
}
