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
struct Field:Solver {
  map<Pt,int> f,g; int depth,K,W;
  void build(int d,int r,int type, int mode=0){
    depth=d; K=d+r; W=K+2;
    for(int k=-K;k<=K;k++)
      for(int t=-K;t<=K;t++)
        for(int z=t-W;z<=t+W;z++){
          Pt p{k,z,t}; f[p]=add(); g[p]=add();
          if(type && !(p==O)) cl({-f[p],-g[p]});
        }
    for(auto&&[p,v]:f) {
      for(int i:{1,-1}) {
        auto&w=i==1?f:g;
        vector<int> a{};
        for(Pt e:D) if(w.count(p-e*i))a.push_back(w.at(p-e*i));
        if(a.size()==4)exact(w[p],a);
      }
    }
    cl({f[O]}); if(type)cl({g[O]});
  }
  vector<int> A(int word,int r,int i){
    auto&w=i==1?f:g; vector<int> a; Pt p=O;
    for(int j=0;j<r;j++){p=p-D[word%4]*i;word/=4;a.push_back(w.at(p));}
    return a;
  }
  double dt(){return 1.*clock()/CLOCKS_PER_SEC;}
  int sat(vector<int>a,vector<int>b,int cap){
    for(int t:a)c.assume(t);
    for(int t:b)c.assume(t);
    if(cap)c.limit("conflicts",cap); return c.solve();
  }
};
string wstr(int i,int d){
  string s;
  while(d--){s+="XMCT"[i%4];i/=4;}return s;
}
int main(int argc,char**argv) {
 int d=atoi(argv[1]),r=atoi(argv[2]),cap=atoi(argv[3]),maxbad=atoi(argv[4]);
 Field A,B; A.build(d,r,0);B.build(d,r,1);
 int ns=1<<(d*2),bad=0,good=0,unk=0;
 vector<int> words;
 for(int i=0;i<ns;i++){
  auto s=A.sat(A.A(i,d,1),{},cap);
  if(s==20){bad++;if(bad<=maxbad)cout<<"single "<<wstr(i,d)<<endl;}
  else {words.push_back(i);if(!s)unk++;}
 }
 cout<<"Single total "<<words.size()<<" of "<<ns<<" unk "<<unk<<" time "<<A.dt()<<endl;
 bad=unk=0;
 int n[4][4][3]={};
 int count[1024]={};
 for(int i:words) for(int j:words)if(j<=i){
   auto s=B.sat(B.A(i,d,1),B.A(j,d,-1),cap);
   n[i%4][j%4][s/10]++;
   if(s==20){bad++;if(bad<=maxbad)cout<<"bad "<<wstr(i,d)<<' '<<wstr(j,d)<<endl;}
   else {++count[i];if(j<i)++count[j];if(s)good++;else unk++;}
   if(B.dt()>25){cerr<<"timeout "<<i<<" "<<j<<endl;goto end;}
 }
 end:
 for(int i=0;i<4;i++) {for(int j=0;j<4;j++)cout<<n[i][j][1]<<"/"<<n[i][j][2]<<"/"<<n[i][j][0]<<" "; cout<<endl;}
 for(int i:words) if(!count[i])cout<<wstr(i,d)<<" ";
 cout<<endl<<"Pair total "<<good<<" bad "<<bad<<" unk "<<unk<<" time "<<B.dt()<<endl;
}
