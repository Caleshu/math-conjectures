// Exploratory local entailment search. Excludes no global case by itself.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
#include <set>
#include <string>
#include <cadical.hpp>
using namespace std;
struct Solver{
    CaDiCaL::Solver c;
    int n=0;
    int add(){return ++n;}
    void cl(const vector<int>& x){for(int a:x)c.add(a);c.add(0);}
    int conj(const vector<int>& x){
        int v=add(); vector<int>a{v};
        for(int t:x){cl({-v,t});a.push_back(-t);}
        cl(a); return v;
    }
    void exact(int y,vector<int>& x){
        vector<int>w=x;w.push_back(-y);cl(w);
        for(int i=0;i<x.size();i++){
            for(int j=0;j<i;j++)cl({-y,-x[i],-x[j]});
            w=x;w.push_back(y);w[i]=-w[i];cl(w);
        }
    }
};

#include <ctime>
#include <numeric>
struct Sample:Solver{
 int L,a,d,t;
 vector<int>x,y;
 int vr(const vector<int>&v,int j){return v[(j+3*L)%L];}
 Sample(int n,int i,int j,int q,int profile):L(n),a(i),d(j),t(q){
   c.set("quiet",1); c.configure("plain");
   int e[4]={a,a+d,a+2*d,t};
   for(int i=0;i<L;i++){x.push_back(add());y.push_back(add());}
   cl(x);cl(y);
   for(int i=0;i<L;i++){
     for(auto v:{&x,&y}){
       vector<int>u;for(int b:e)u.push_back(vr(*v,i-b));
       exact(vr(*v,i),u);
     }
     cl({-x[i],-vr(y,-i)});
   }
   if(profile>=0){
     cl({(profile&16)?x[0]:-x[0]});
     for(int j=0;j<4;j++)cl({(profile&(1<<j)?1:-1)*vr(x,e[j])});
   }
 }
 int go(int lim){
   c.limit("conflicts",lim);
   int r=c.solve();
   if(r==10){
    cout<<L<<" "<<a<<" "<<d<<" "<<t;
    for(auto v:{&x,&y}){
      cout<<" ";for(int k:*v)cout<<(c.val(k)>0);
    }
    cout<<endl;
   }
   return r;
 }
};
int main(int argc,char**argv){
 int prof=atoi(argv[1]),lo=atoi(argv[2]),hi=atoi(argv[3]),lim=atoi(argv[4]),mode=atoi(argv[5]),T=atoi(argv[6]),n=0,s=0,u=0;
 // Test representatives for the spatial increment. Mode 2 samples alternate offsets.
 for(int L=lo;L<=hi;L++){
  for(int d=0;d<=(L+1)/2;d++){
    if(mode&1&&d!=1)continue;
    if(mode&4&&d==1)continue;
    int last=0;
    if(mode&2)d=1;
    for(int t=1;t<L;t++){
      if(mode&2&&gcd(L,t)!=1)continue;
      if(mode&2)last=t;else{last=1;}
      for(int a=0;a<L;a++){
       if(a%L==0||(a+2*d)%L==0||a==last||(a+2*d)%L==last)continue;
       if(!(mode&2)&&a>(2*L-a-2*d)%L&&d==0)continue;
       Sample p(L,a,d,last,prof);int r=p.go(lim);n++;s+=r==10;u+=r==0;
       if(clock()>T*CLOCKS_PER_SEC){cerr<<"cut "<<L<<" "<<a<<" "<<d<<" "<<t<<"\n";goto end;}
      }
      if(!(mode&2))break;
    }
    if(mode&2)break;
  }
 }
 end:cerr<<"tested "<<n<<" sat "<<s<<" timeout "<<u<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
