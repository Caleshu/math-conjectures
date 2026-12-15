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

// Study the transfer of a condition imposed on the two summands along several directions.
using State=set<int>;
vector<Pt> moves;
struct Test{
    map<Pt,State> possible;
    vector<State> sets;
    int w,l,k,r,m,lim,debug;
    double tm(){return 1.*clock()/CLOCKS_PER_SEC;}
    int diff(Pt p){return p.k*10000+p.z*100+p.t*2;}
    void run(){
        set<Pt>A;
        for(auto d:D){
            A.insert(d);
            if(debug&1)A.insert(O-d);
            if(debug&2)for(auto e:D){
                A.insert(d+e);
                if(!(d==e))A.insert(d-e);
            }
        }
        moves.assign(A.begin(),A.end());
        Space base(w,l,k,m,r,T);
        int j;State U;
        while((j=base.get(lim))>=0){
            U.insert(j);base.block(j);
            if(j!=base.rev(j)){U.insert(base.rev(j));base.block(base.rev(j));}
        }
        if(j==-2){cout<<"universe cutoff"<<endl;return;}
        sets.push_back(U);cout<<"states "<<U.size()<<"\n";
        vector<string> paths(1);
        vector<int> values(1);
        for(int i=0;i<sets.size()&&i<200;i++){
            for(int a=0;a<moves.size();a++){
                Pt d=moves[a];if(i>0&&possible[d].empty())continue;
                Space s(w,l,k,m,r,d);
                State p=U,bad;
                if(i) p=possible[d];
                for(int x:U)if(!sets[i].count(x))bad.insert(x);
                s.allow(bad);
                for(int x:U)if(!p.count(x))s.block(x);
                while(!p.empty()&&(j=s.get(lim))>=0){
                    s.block(j); p.erase(j);
                    if(j!=s.rev(j)){s.block(s.rev(j));p.erase(s.rev(j));}
                }
                if(j==-2){cout<<"cutoff "<<i<<" "<<a<<" "<<p.size()<<endl;continue;}
                if(i==0)possible[d]=p;
                if(p.empty())continue;
                int hit=-1;
                for(int t=0;t<sets.size();t++)if(includes(sets[t].begin(),sets[t].end(),p.begin(),p.end())){hit=t;break;}
                // A smaller set at an earlier sum can imply what was already required.
                int rev=-1;
                for(int t=0;t<sets.size();t++)if(includes(p.begin(),p.end(),sets[t].begin(),sets[t].end())){rev=t;break;}
                string path=paths[i]+string(1,'a'+a);
                int v=values[i]+diff(d);
                if(rev!=-1||i==0||(debug&4))cout<<path<<" "<<p.size()<<" v "<<v<<" sup "<<rev<<" sub "<<hit<<" t "<<tm()<<endl;
                if(find(sets.begin(),sets.end(),p)==sets.end()){
                    paths.push_back(path);values.push_back(v);sets.push_back(p);
                }
                if(tm()>14)return;
            }
        }
        cout<<"found "<<sets.size()<<" time "<<tm()<<endl;
    }
};
int main(int argc,char**argv){
    if(argc<8)return 1;
    Test t;t.w=atoi(argv[1]);t.l=atoi(argv[2]);t.k=atoi(argv[3]);t.m=atoi(argv[4]);t.r=atoi(argv[5]);t.lim=atoi(argv[6]);t.debug=atoi(argv[7]);
    t.run();
}
