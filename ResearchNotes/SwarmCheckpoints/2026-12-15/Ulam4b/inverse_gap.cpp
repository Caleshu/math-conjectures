// Exploratory search on the exact inverse recurrence, not a proof dependency
#include <cstdio>
#include <cassert>
#include <algorithm>
#include <vector>
#include <array>
#include <iostream>
#include <ctime>
#include <cadical.hpp>
using namespace std;
struct InvGap{
    CaDiCaL::Solver s;
    int b,T,K,p,N,W;
    array<int,4> D;
    int pos(int k,int j){int r=p-k*T+j;assert(r>0&&r<=N);return r;}
    void cl(initializer_list<int> a){for(int q:a)s.add(q);s.add(0);}
    void eq(int x){
        s.add(-x);for(int d:D)s.add(x-d);s.add(0);
        for(int d:D){
            for(int e:D)if(d>e)cl({-x,-(x-d),-(x-e)});
            s.add(x);for(int e:D)s.add((e==d?-1:1)*(x-e));s.add(0);
        }
    }
    InvGap(int h,int k,int maxW):b(h-1),T(2*b*b+b-2),K(k),p(k*T+1),N(p+T-1),W(maxW),D({2,b+2,2*b+2,T}){
        s.set("quiet",1);s.configure("plain");
        cl({p});
        for(int x=p+maxW;x<=N;x++)cl({-x});
        for(int x=T+1;x<=N;x++)eq(x);
    }
    int query(int w,int lim,int output){
        for(int j=w;j<W;j++)s.assume(-pos(0,j));
        if(output&4)s.assume(pos(0,w-1));
        if(output&8)s.assume(pos(0,b));
        if(output&16)s.assume(-pos(0,b));
        if(output&32)s.assume(-pos(0,2));
        if(output&64)s.assume(pos(0,2));
        s.limit("conflicts",lim);
        int r=s.solve();
        printf("h%d K%d w%d %s %.2f",b+1,K,w,r==10?"yes":r==20?"no":"?",double(clock())/CLOCKS_PER_SEC);
        if(r==10){
            for(int j=0;j<w;j++)if(s.val(pos(0,j))>0)printf(" %d",j);
            if(output&1){
                for(int k=0;k<=K;k++){
                    printf("\n%d ",k);
                    for(int j=0;j<(output&2?T:3*b+6);j++){
                        if(j>b&&j<b*2-6)continue;
                        putchar(s.val(pos(k,j))>0?'#':'.');
                    }
                }
            }
        }puts("");fflush(stdout);
        return r;
    }
};
int main(int argc,char**argv){
 if(argc<6)return 1;int h=atoi(argv[1]),k=atoi(argv[2]),lo=atoi(argv[3]),hi=atoi(argv[4]),lim=atoi(argv[5]),output=argc>6?atoi(argv[6]):0;
 InvGap g(h,k,hi);for(int j=lo;j<=hi;j++){
   if(double(clock())/CLOCKS_PER_SEC>15)return 0;
   if(g.query(j,lim,output)==10&&!(output&4))break;
 }
}
