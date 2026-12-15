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
#include <algorithm>
#include <functional>
#include <numeric>
#include <tuple>
using ll=long long;
struct Space:Solver{
    int w,l,dk,base,mode,range;
    map<Pt,int>a,b;
    vector<Pt> pts;
    vector<int> old;
    Pt move;
    vector<vector<int>> targets;
    Space(int W,int L,int K,int m,int r,Pt pt):w(W),l(L),dk(K),mode(m),range(r),move(pt){
        c.set("quiet",1);c.configure("plain");
        for(int i=min(-dk,pt.k-dk);i<=max(dk,pt.k+dk);i++)
         for(int t=min(-l,pt.t-l);t<=max(l,pt.t+l);t++)
          for(int j=min(-w,pt.z-pt.t-w);j<=max(w,pt.z-pt.t+w);j++){
            Pt u{i,t+j,t};pts.push_back(u); a[u]=add();b[u]=add();
          }
        for(auto u:pts){
            for(int e:{-1,1}){
                auto &v=e<0?a:b;vector<int> p;
                for(Pt d:D)if(v.count(u+d*e))p.push_back(v.at(u+d*e));
                if(p.size()==4)exact(v.at(u),p);
            }
        }
        cl({a.at(O)});cl({b.at(pt)});
        old=sig(O,pt);
        assert(!old.empty()&&old.size()<31);
        base=old.size()/2;
        for(Pt u:pts){
            if(r>0&&!(norm(u)<=r || norm(pt-u)<=r))continue;
            auto s=sig(u,u);
            if(s.empty())continue;
            s.insert(s.begin(),{a.at(u),b.at(u)});targets.push_back(s);
        }
    }
    int norm(Pt u){return abs(u.k)+max(abs(u.t),abs(u.z-u.t));}
    vector<int> sig(Pt p,Pt q){
        vector<int> s;
        for(int x:{0,1}){
            Pt v=x?q:p;
            auto &f=x?b:a;
            auto at=[&](Pt d){Pt u=x?v-d:v+d;s.push_back(f.count(u)?f.at(u):0);};
            if(mode&1)for(Pt d:D)at(d);
            if(mode&2)for(Pt d:D)at(O-d);
            if(mode&4)for(Pt d:{J,O-J})at(d);
            if(mode&8)for(Pt d:{J*2,O-J*2})at(d);
            if(mode&16)for(Pt d:{T-X,T-Y,T-Z})at(d);
            if(mode&32)for(Pt d:{X-T,Y-T,Z-T})at(d);
            if(mode&64)for(Pt d:{X,Y,Z})at(d);
            if(mode&128)for(Pt d:{T})at(d);
            if(mode&256)for(Pt d:{X,Y,Z})at(d+T);
            if(mode&512)for(Pt d:{X*2,X+Y,Y*2,Y+Z,Z*2})at(d);
        }
        if(*min_element(s.begin(),s.end())==0)return {};
        return s;
    }
    int rev(int u){int mask=(1<<base)-1;return (u>>base)|((u&mask)<<base);}
    void block(int u){
        vector<int> s;int j=0;
        for(int x:old)s.push_back((u&(1<<(j++)))?-x:x);
        cl(s);
    }
    int get(int lim){
        c.limit("conflicts",lim);int v=c.solve();
        if(v!=10)return v==20?-1:-2;
        int x=0,j=0;
        for(int y:old){if(c.val(y)>0)x|=1<<j; j++;}
        return x;
    }
    int forbid(vector<int> vec,const vector<int>&s,int j){
        if(vec.empty())return -1;
        if(j==s.size())return -2;
        vector<int> full[2];
        for(int m:vec)full[m>>(j-2)&1].push_back(m);
        int p=forbid(full[0],s,j+1),q=forbid(full[1],s,j+1);
        if(p==q)return p;
        if(p==-1&&q==-2)return s[j]; // avoiding this short code for potential collision in signs
        int z=add();
        for(int v:{0,1}){
           int x=v?q:p;if(x==-2)continue;
           if(x==-1)cl({-z,v?-s[j]:s[j]});
           else cl({-z,v?-s[j]:s[j],x});
        }
        return z;
    }
    void allow(const set<int> &bad){
        vector<int> vec(bad.begin(),bad.end());
        for(auto &s:targets){
            int z=forbid(vec,s,2);
            if(z==-2)continue;
            if(z==-1)cl({-s[0],-s[1]});
            else cl({-s[0],-s[1],z});
        }
    }
};
int main(int argc,char**argv){
    if(argc<7)return 1;
    int W=atoi(argv[1]),L=atoi(argv[2]),K=atoi(argv[3]),m=atoi(argv[4]),r=atoi(argv[5]),lim=atoi(argv[6]),cut=100000;
    Pt mv=T;if(argc>9)mv={atoi(argv[7]),atoi(argv[8]),atoi(argv[9])};
    set<int>A,B;int bits;
    auto now=[](){return 1.*clock()/CLOCKS_PER_SEC;};
    for(int j=-1;j<10;j++){
        Space s(W,L,K,m,r,mv);bits=s.base;
        if(j>=0)s.allow(B);
        for(int k:B)s.block(k);
        int p=0,u=0;
        auto &S=j<0?A:B;
        if(j>=1&&B.size()*2>A.size()&&A.size()-B.size()<128) {
            // no special optimizations needed
        }
        while((u=s.get(lim))>=0){
            S.insert(u);s.block(u);
            if(s.rev(u)!=u){S.insert(s.rev(u));s.block(s.rev(u));}
            p++;
            if(p>cut||now()>12)break;
        }
        cout<<"it "<<j<<" w "<<s.targets.size()<<" n "<<s.n<<" u "<<u<<" count "<<p<<" states "<<S.size()<<" left "<<(A.size()-B.size())<<" time "<<now()<<endl;
        if(now()>12||p>cut||u!=-1)return 2;
        if(p==0||B.size()==A.size())break;
    }
    int n=0;
    for(int x:A)if(!B.count(x)&&n++<18)cout<<hex<<(x&((1<<bits)-1))<<","<<(x>>bits)<<" ";
    cout<<endl;
}
