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
struct Pt {
    int k,z,t;
    Pt operator+(Pt x)const{return {k+x.k,z+x.z,t+x.t};}
    Pt operator-(Pt x)const{return {k-x.k,z-x.z,t-x.t};}
    Pt operator*(int i)const{return {i*k,i*z,i*t};}
    bool operator<(Pt x)const{return tie(k,z,t)<tie(x.k,x.z,x.t);}
    bool operator==(Pt x)const{return k==x.k&&z==x.z&&t==x.t;}
};
Pt O{0,0,0},X{0,0,1},Y{0,1,1},Z{0,2,1},T{1,0,0},J{0,1,0};
vector<Pt>D={X,Y,Z,T};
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
#include <string>
int main(int argc,char**argv){
 int h=atoi(argv[1]),k=atoi(argv[2]),extra=atoi(argv[3]),lim=atoi(argv[4]),op=argc>5?atoi(argv[5]):0,inc=argc>6?atoi(argv[6]):1;
 int b=h-1,M=h+1,C=2*h,T=b*C-M,L=(k+extra)*T;
 vector<int>D{2,M,C,T},F(L),G(L),first(T),ch(T);
 Solver p;p.c.set("quiet",1);p.c.configure("plain");
 F[0]=1;
 for(int i=0;i<L;i++){
  if(i){int cnt=0;for(int d:D)if(i>=d)cnt+=F[i-d];F[i]=cnt==1;}
  G[i]=p.add();if(i<k*T&&F[i])p.cl({-G[i]});
 }
 for(int i=0;i<L-T;i++){
   vector<int>u;for(int d:D)u.push_back(G[i+d]);
   p.exact(G[i],u);
 }
 int calls=0,sat=0,unk=0,known=0;
 string word;
 for(int i=0;i<T;i++){
  int a=G[i];
  if(i%inc==0){
    calls++;
    if(F[i]){word+='.';known++;}
    else if(i>=C&&F[i+T-C]&&(op&1)){word+=':';known++;}
    else{
      p.c.assume(a);
      p.c.limit("conflicts",lim);int r=p.c.solve();
      if(r==10){sat++;word+='#';}
      else if(r==20)word+='x';else {unk++;word+='?';}
    }
  }
  if(op&1)p.cl({-a});
  if(clock()>8*CLOCKS_PER_SEC)break;
 }
 cout<<h<<" k "<<k<<" extra "<<extra<<" op "<<op<<" # "<<calls<<" known "<<known<<" sat "<<sat<<" timeout "<<unk<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
 if(op&2)for(int i=0;i<word.size();i+=C)cout<<word.substr(i,C)<<endl;
}
