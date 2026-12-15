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
struct Field:Solver{
    int L,R,B;
    vector<Pt> p;
    map<Pt,int> f,g;
    map<Pt,vector<int>> sig;
    int limit;
    int count=0;
    Field(int w,int t,int k,int r,int mode,int h,int root,int maxc,bool test=false):L(w),R(t),B(k),limit(maxc){
        c.set("quiet",1); c.configure("plain");
        for(int a=-k;a<=k;a++)for(int j=-t;j<=t;j++)for(int i=-w;i<=w;i++){
            Pt q{a,i+j,j};
            f[q]=add();g[q]=add();p.push_back(q);
        }
        sort(p.begin(),p.end());int prev=0;
        long long b=127,T0=2*b*b+b-2;
        auto pos=[&](Pt x){return T0*x.k+b*x.z+2*x.t;};
        vector<char> fref(T0+(10*w+6)*b); fref[0]=1;
        for(int i=1;i<fref.size();i++){int u=0;for(auto d:D)if(pos(d)<=i)u+=fref[i-pos(d)];fref[i]=u==1;}
        auto get=[&](const map<Pt,int>& mp,Pt p){return mp.count(p)?mp.at(p):0;};
        for(Pt q:p){
            if(q==O){cl({f[q]});if(test)cl({g[q]});}
            if(!test || q<O || h>0 && !(q==O))cl({-f[q],-g[q]});
            for(int dir:{-1,1}){
                auto &a=dir==-1?f:g;
                vector<int> parents;
                for(Pt d:D)if(a.count(q+d*dir))parents.push_back(a[q+d*dir]);
                if(parents.size()!=4)continue;
                if(dir==-1 && root!=0 && !(O<q)){
                    int v=add();
                    for(int x:parents)cl({-v,-x});
                    for(Pt i:p)if(pos(i-q)<fref.size() || i<q) { long long j=pos(i-q);cl({-v,(j>=0&&fref[j]?1:-1)*f.at(i)});}
                    parents.push_back(v);
                }
                exact(a[q],parents);
            }
            if(O<q || (q.k < -r || abs(q.t)>r || abs(q.z-q.t)>r+1))continue;
            vector<int> s;
            for(Pt d:D)s.push_back(get(g,q+d));
            if(mode&1)for(Pt d:D)s.push_back(get(f,q+d));
            if(mode&2)for(Pt d:D)s.push_back(get(f,q-d));
            if(mode&4)for(Pt d:D)s.push_back(get(g,q-d));
            if(mode&8)for(Pt d:{J,O-J})s.push_back(get(g,q+d));
            if(mode&16)for(Pt d:{J,O-J})s.push_back(get(f,q+d));
            if(mode&32)for(Pt d:{X+T,Y+T,Z+T,T+T})s.push_back(get(g,q+d));
            if(mode&64)for(Pt d:{X-T,Y-T,Z-T})s.push_back(get(g,q+d));
            if(mode&128)for(Pt d:{T-X,T-Y,T-Z})s.push_back(get(g,q+d));
            if(mode&256)for(Pt d:{T-X,T-Y,T-Z})s.push_back(get(f,q+d));
            if(!*min_element(s.begin(),s.end()))continue;
            if(!test||q<O)sig[q]=s;
            if(test&&q==O)sig[q]=s;
        }
    }
    void block(const Pt u,int m){
        vector<int>a{-f[u]};int j=0;
        for(int x:sig[u])a.push_back(m&(1<<(j++))?-x:x);
        cl(a);
    }
    void restrict(const set<int>& forbidden,int hi){
        for(auto &kv:sig){
            auto q=kv.first;
            if(q==O)continue;
            if(hi<0)for(int a:forbidden)block(q,a);
            else {
                vector<int> l{-f[q]};
                for(int m=0;m<hi;m++)if(!forbidden.count(m)){
                    vector<int>a;int j=0;
                    for(int x:kv.second)a.push_back(m&(1<<(j++))?x:-x);
                    l.push_back(conj(a));
                }
                cl(l);
            }
        }
    }
    int query(){
        c.limit("conflicts",limit);
        int a=c.solve();
        if(a!=10)return a==20?-1:-2;
        int m=0,j=0;
        for(int x:sig[O]){if(c.val(x)>0)m|=1<<j; j++;}
        return m;
    }
};
int main(int argc,char**argv){
    int w=4,t=3,k=2,r=1,m=atoi(argv[1]),root=1,maxc=400;
    if(argc>2)r=atoi(argv[2]);
    if(argc>3)root=atoi(argv[3]);
    if(argc>4)maxc=atoi(argv[4]);
    if(argc>5){w=atoi(argv[5]);t=w;k=w-1;}
    int test=1;
    set<int> universe,good,danger;
    {
        Field s(w,t,k,r,m,1,root,maxc);
        int c=0,a;
        while((a=s.query())>=0){
            s.block(O,a);universe.insert(a);
            if(c++>5000){cout<<"too many states"<<endl;return 1;}
        }
        cout<<"Potential states "<<universe.size()<<" result "<<a<<endl;
        if(a!=-1)return 2;
    }
    for(int round=0;round<10;round++){
        danger=universe;
        for(int a:good)danger.erase(a);
        if(danger.empty())break;
        Field s(w,t,k,r,m,1,root,maxc);
        for(int a:good)s.block(O,a);
        s.restrict(danger,-1);
        int a,n=0;
        while((a=s.query())>=0){
            if (m==0&&round==0)cout<<"initial "<<a<<endl;
            good.insert(a);s.block(O,a);n++;
        }
        cout<<"iter "<<round<<" reached "<<n<<" remaining "<<universe.size()-good.size()<<" result "<<a<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
        if(a!=-1)return 2;
        if(n==0)break;
    }
    if(danger.size()<16){cout<<"left ";for(int a:danger)cout<<a<<" ";cout<<endl;}
    Field s(w,t,k,r,m,1,root,10000,true);
    s.restrict(danger,-1);cout<<"isolated hit "<<s.query()<<endl;
}
