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
#include <numeric>
#include <sstream>
struct Per:Solver{
 int L,b,shift; vector<int> a,o; int vr(int x){return a[(x%L+L)%L];}
 Per(int l,int h,int s):L(l),b(h-1),shift(s){
  c.set("quiet",1);
  vector<int>d{2,h+1,2*h,2*b*b+b-2};
  for(int i=0;i<L;i++)a.push_back(add());
  cl(a);
  for(int i=0;i<L;i++){
    vector<int> x; for(int j:d)x.push_back(vr(i-j));
    exact(a[i],x);cl({-a[i],-vr(s-i)});
  }
  for(int d=1;d<=L/2;d++)if(!(L%d)){
     vector<int> t;
     for(int i=0;i<L;i++)
        t.push_back(conj({a[i],-vr(i-d)}));
     cl(t);
  }
 }
 int run(int lim){
   c.limit("conflicts",lim);int r=c.solve();
   if(r==10){
    cout<<"L="<<L<<" h="<<b+1<<" s="<<shift<<" ";
    for(int i=0;i<L;i++)cout<<".1"[c.val(a[i])>0];
    cout<<endl;
   }
   return r;
 }
};
int main(int argc,char**argv){
 int lo=atoi(argv[1]),hi=atoi(argv[2]),m=atoi(argv[3]),lim=atoi(argv[4]),maxrun=argc>5?atoi(argv[5]):20;
 int n=0,ok=0,unk=0;
 for(int L=lo;L<=hi;L++){
   set<int> hs;
   long long h=8;
   for(int i=3;i<=max(m,4*L)+5;i++){
    h%=L;
    if((!m||i==m)&&!hs.insert(h).second)break;
    if(m&&i>m)break;
    if(!m||i==m)for(int s=0;s<=!(L%2);s++){
      Per p(L,h,s);int r=p.run(lim);
      n++;if(!r)unk++;if(r==10)ok++;
      if(clock()>maxrun*CLOCKS_PER_SEC){cerr<<"cut at "<<L<<endl;goto end;}
    }
    h=h*2;
   }
 }
 end:cout<<"cases "<<n<<" solutions "<<ok<<" unknown "<<unk<<" seconds "<<1.*clock()/CLOCKS_PER_SEC<<endl;
}
