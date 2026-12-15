#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#define P 11
#define R (P-1)
static int m[R], v[R], suffix[R+1], row[R+1], basis[R][R+1], used[R], n;
static uint64_t raw,canon,filtered,systems,byh[P],bad;
static int inv[R+1]={0,1,6,4,3,9,2,8,7,5,10};
static int mod(int z){return (z+P*P)%P;}
static int inconsistent_row(int s){
    for(int j=0;j<R;j++) row[j]=v[j];
    row[R]=mod(-s/P);
    for(int j=0;j<R;j++){
        int a=row[j];
        if(!a) continue;
        if(!used[j]){
            used[j]=1;
            for(int k=j;k<=R;k++) basis[j][k]=mod(inv[a]*row[k]);
            return 0;
        }
        for(int k=j;k<=R;k++) row[k]=mod(row[k]-a*basis[j][k]);
    }
    return row[R]!=0;
}
static int enumerate_subsets(int i,int rem,int sum){
    if(rem==0){
        if(sum%P) return 0;
        for(int j=i;j<R;j++) v[j]=0;
        return inconsistent_row(sum);
    }
    if(i==R || suffix[i]<rem) return 0;
    int lo=rem-suffix[i+1];
    if(lo<0)lo=0;
    int hi=rem<m[i]?rem:m[i];
    for(int q=lo;q<=hi;q++){
        v[i]=q;
        if(enumerate_subsets(i+1,rem-q,sum+(i+1)*q))return 1;
    }
    return 0;
}
static void check(void){
    raw++;
    int h=0,d=0;
    for(int j=0;j<R;j++)if(m[j]>h)h=m[j];
    if(h>=P)return; // high multiplicity theorem in the accompanying note
    for(int a=2;a<P;a++){
        for(int j=0;j<R;j++){
            int x=m[(a*(j+1))%P-1];
            if(x<m[j])return;
            if(x>m[j])break;
        }
    }
    canon++;
    for(int k=1;k<=h;k++){
        int s=0;
        for(int j=0;j<R;j++)s+=m[j]>=k;
        d+=s*s/4;
    }
    if(d>=2*P-1){filtered++;return;} // Lemma 4.1 reduction in the note
    systems++;byh[h]++;
    memset(used,0,sizeof used);
    for(int j=R-1;j>=0;j--)suffix[j]=suffix[j+1]+m[j];
    if(enumerate_subsets(0,P,0)||enumerate_subsets(0,P+1,0))return;
    bad++;
    for(int j=0;j<R;j++)printf("%d ",m[j]);
    puts("has a consistent system");
}
static void profiles(int j,int left){
    if(j==R-1){m[j]=left;check();return;}
    for(int q=0;q<=left;q++){m[j]=q;profiles(j+1,left-q);}
}
int main(void){
    n=2*P-1;
    profiles(0,n);
    printf("all profiles %llu; orbits after h filter %llu; layer exclusions %llu; checked systems %llu; consistent %llu\n",(unsigned long long)raw,(unsigned long long)canon,(unsigned long long)filtered,(unsigned long long)systems,(unsigned long long)bad);
    for(int h=1;h<P;h++) if(byh[h])printf("h=%d: %llu\n",h,(unsigned long long)byh[h]);
    return bad||raw!=14307150||systems!=371310||filtered!=967027;
}
