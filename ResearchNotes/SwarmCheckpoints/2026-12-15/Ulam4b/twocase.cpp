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
    int next,cap;
    void atmost(int lo,int hi,int w){
        vector<int>a;
        for(int i=lo;i<=hi;i++){
            vector<int>u;
            for(int j=0;j<=w && j<=i-lo;j++){
                int v=++next;
                if(j==0)cl({-i,v});else cl({-i,-a[j-1],v});
                if(j<a.size())cl({-a[j],v});
                if(j==w)cl({-v}); u.push_back(v);
            }
            a.swap(u);
        }
    }
    void atleast2(int lo,int hi,int t){
        int v=0;
        // At each start from lo through hi, require a 1 in the next t positions
        // and in all intervals obtained by deleting a specified member? use only gap
        int jump=max(1,t/10);
        for(int j=lo;j<=hi;j+=jump){
            for(int i=j;i<j+t;i++)s.add(i);s.add(0);
        }
    }
    InvGap(int h,int k,int w,int flags,int length):b(h-1),T(2*b*b+b-2),K(k),p(k*T+1),N(p+T-1),W(w),D({2,b+2,2*b+2,T}){
        s.set("quiet",1);s.configure("plain");
        next=N;
        for(int x=T+1;x<=N;x++)eq(x);
        atmost(p,N,w);
        if(flags&1)cl({p});
        if(flags&2){cl({p-1});cl({-N});}
        if(flags&4)cl({N});
        if(flags&8)atleast2(1,p,T-b);
        if(flags&16)for(int j=0;j<2*h;j++)cl({-(N-j)});
        if(length>0)for(int j=length;j<T;j++)cl({-pos(0,j)});
        if(length<0)for(int j=0;j<-length;j++)cl({-pos(0,j)});
    }
    double tm(){return double(clock())/CLOCKS_PER_SEC;}
    void test(int lim,int n){
        printf("h%d K%d wt %d N %d ",b+1,K,W,next);fflush(stdout);
        for(int i=0;i<n;i++){
            s.limit("conflicts",lim);int r=s.solve();
            printf("%s %.2f ",r==10?"sat":r==20?"no":"?",tm());
            if(r!=10){puts("");return;}
            vector<int>a;
            for(int j=0;j<T;j++)if(s.val(p+j)>0)a.push_back(j);
            if(a.size()<12){for(int x:a)printf("%d,",x);}
            else printf("count %zu",a.size());
            printf("  ");
            for(int j=1;j<=min(10,K);j++){
                int m=0;for(int x=0;x<T;x++)m+=s.val(pos(j,x))>0;
                printf("%d,",m);
            }
            puts("");fflush(stdout);
            if(tm()>12)return;
            if(a.empty())return;for(int x:a)s.add(-(p+x));s.add(0);
        }
    }
};

int main(int argc,char**argv){
 int h=atoi(argv[1]),k=atoi(argv[2]),which=atoi(argv[3]),lim=atoi(argv[4]),mode=argc>5?atoi(argv[5]):0,width=argc>6?atoi(argv[6]):1;
 InvGap g(h,k,2,2,0);
 int b=g.b,T=g.T,C=2*h,M=h+1;
 int a=which==1?3*b+2:T-b,c=which==1?M:C;
 g.cl({g.N-a});g.cl({g.N-c});
 if(mode&1){
  int q[4]={};
  for(int i=g.p-1;i>=max(1,g.p-width*T);i-=T){
   for(int x=i;x>i-T&&x>0;x--){
    for(int j=3;j>=1;j--){
      int v=++g.next;if(q[j])g.cl({-v,q[j],x});else g.cl({-v,x});
      if(j>1){if(q[j]&&q[j-1])g.cl({-v,q[j],q[j-1]});else if(q[j-1])g.cl({-v,q[j-1]});else g.cl({-v});}
      q[j]=v;
    }
   }
   g.cl({q[3]});for(int &v:q)v=0;
  }
 }
 g.s.limit("conflicts",lim); int r=g.s.solve();
 cout<<h<<" "<<k<<" "<<which<<" r "<<r<<" cpu "<<g.tm()<<endl;
 if(r==10){
   if(mode&2)for(int j=1;j<=k;j++){
    vector<int>x;
    for(int i=0;i<T;i++)if(g.s.val(g.N-j*T-i)>0)x.push_back(i);
    cout<<j<<" "<<x.size()<<" ";if(x.size()<20)for(int v:x)cout<<v<<",";
    cout<<endl;
   }
 }
}
