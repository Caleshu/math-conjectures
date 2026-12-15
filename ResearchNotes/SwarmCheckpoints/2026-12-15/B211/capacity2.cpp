// Test whether the 100 smooth labels fit in 53 pairs, without row constraints.
#include <cassert>
#include <cstdio>
#include <algorithm>
using namespace std;
int p[6]={2,3,5,7,11,13},h[212],listn[6][50],n[6],v[53];
long long cnt[7];
void search(int i){
    ++cnt[i];
    if(i==6)return;
    for(int w=i?0:1;w<(i?53:2);w++){
        int j=0;
        for(;j<n[i];j++){
            int t=listn[i][j];int z=h[t]=(w+h[t/p[i]])%53;
            if(v[z]>=2) break;
            v[z]++;
        }
        if(j==n[i])search(i+1);
        while(j>0)v[h[listn[i][--j]]]--;
    }
}
int main(){
    int total=1;
    for(int t=2;t<=211;t++){
        int k=t,r=-1;for(int i=0;i<6;i++)while(k%p[i]==0)k/=p[i],r=i;
        if(k==1){assert(n[r]<50);listn[r][n[r]++]=t;total++;}
    }
    assert(total==100);v[0]=1;
    search(0);
    for(long long i:cnt)printf("%lld ",i);
    puts("through 13");return 0;
}
