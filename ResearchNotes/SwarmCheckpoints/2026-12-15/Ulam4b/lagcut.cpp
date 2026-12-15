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
#include <tuple>
using namespace std;
int w=3,h=3,b=2,depth=1,limit=800,mode=1,order=0,root=1,cap=2,dir=1;
long long pos(Pt u){return 32383LL*u.k+127*u.z+2*u.t;}
int norm(Pt u){return abs(u.k)+max(abs(u.t),abs(u.z-u.t));}
map<Pt,vector<unsigned char>> lang;
vector<Pt> shifts;
vector<int>prefixF;
void initialize(){
    auto add=[&](Pt x){shifts.push_back(x);};
    if(mode&1)for(auto d:D)add(d);
    if(mode&2)for(auto d:D)add(O-d);
    if(mode&4){add(J);add(O-J);}
    if(mode&8){add(J*2);add(O-J*2);}
    if(mode&16)for(auto d:{X,Y,Z})add(T-d);
    if(mode&32)for(auto d:{X,Y,Z})add(d-T);
    if(mode&64)for(auto d:{X,Y,Z})add(d);
    if(mode&128)add(T);
    if(mode&256)add(O-T);
    if(mode&512)for(auto d:{X,Y,Z})add(O-d);
    if(mode&1024)for(auto d:{X,Y,Z})add(d+T);
    int m=shifts.size();assert(m<=9);
    set<Pt> U{O};
    for(int i=0;i<depth;i++){
        set<Pt> V=U;
        for(auto e:U)for(auto d:D){
            V.insert(e+d);
            if(cap!=1)V.insert(e-d);
            if(cap&4)for(auto f:D)V.insert(e+d-f);
        }
        U=V;
    }
    for(auto e:U)if(!(e==O)&&(!(cap&2)||(O<e)))
      lang[e].assign(1<<(2*m),0);
    prefixF.resize(32383+30*127);
    prefixF[0]=1;
    for(int i=1;i<prefixF.size();i++){int s=0;for(auto d:D)if(i>=pos(d))s+=prefixF[i-pos(d)];prefixF[i]=s==1;}
}
struct Board:Solver{
    map<Pt,array<int,2>> v;
    int one;
    vector<int> word(Pt p,Pt q){
        vector<int>a;
        for(auto d:shifts)if(v.count(p+d))a.push_back(v.at(p+d)[0]);else return {};
        for(auto d:shifts)if(v.count(q-d))a.push_back(v.at(q-d)[1]);else return {};
        return a;
    }
    int bdd(const vector<int>&a,const vector<unsigned char>&s,int j,int i,vector<map<pair<int,int>,int>>&cache){
        if(j==a.size())return s[i]?one:-one;
        int u=bdd(a,s,j+1,i,cache),r=bdd(a,s,j+1,i+(1<<j),cache);
        if(u==r)return u;
        auto it=cache[j].find({u,r});
        if(it!=cache[j].end())return it->second;
        int g=add();cache[j][{u,r}]=g;
        if(u!=one)cl({-g,a[j],u});if(r!=one)cl({-g,-a[j],r});
        if(u!=-one)cl({g,a[j],-u});if(r!=-one)cl({g,-a[j],-r});
        return g;
    }
    int gate(Pt p,Pt q,const vector<unsigned char>&s){
        vector<int>a=word(p,q);if(a.empty())return one;
        vector<map<pair<int,int>,int>>cache(a.size());return bdd(a,s,0,0,cache);
    }
    long long height(Pt p,Pt q){
        if(order==0)return pos(p);
        if(order==1)return pos(q);
        if(order==2)return pos(q+p);
        if(order==3)return min(pos(p),pos(q));
        return max(pos(p),pos(q));
    }
    vector<pair<Pt,int>> goals;
    bool test;
    Board(bool last=false):test(last){
        c.set("quiet",1);c.configure("plain");
        one=add();cl({one});
        for(int k=-b;k<=b;k++)for(int t=-h;t<=h;t++)for(int z=-w;z<=w;z++)
             v[{k,t+z,t}]={add(),add()};
        for(auto [p,vs]:v){
            if(last&&p==O){cl({vs[0]});cl({vs[1]});}
            else if(last||!(O<p))cl({-vs[0],-vs[1]});
            for(int e=0;e<2;e++){
                vector<int>u;
                for(auto d:D)if(v.count(p+d*(e?1:-1)))u.push_back(v.at(p+d*(e?1:-1))[e]);
                if(u.size()==4){
                    if(!e&&root&&!(O<p)){
                        int z=add();
                        for(auto [q,ss]:v){
                            auto j=pos(q-p);
                            if(j<(long long)prefixF.size())cl({-z,(j>=0&&prefixF[j]?1:-1)*ss[0]});
                        }
                        u.push_back(z);
                    }
                    exact(vs[e],u);
                }else for(int i=1;i<u.size();i++)for(int j=0;j<i;j++)cl({-vs[e],-u[i],-u[j]});
            }
        }
        cl({v[O][0]});
        for(auto &kv:lang){
            auto d=kv.first;
            if(!v.count(d)||word(O,d).empty())continue;
            vector<int> constraints;
            int gctl=add();
            if(!last){
                int a=gate(O,d,kv.second);
                cl({-gctl,v[d][1]});cl({-gctl,-a});
                goals.push_back({d,gctl});
            }
        }
        for(auto [p,vs]:v)if(norm(p)<=dir){
            for(auto &kv:lang){
                auto q=p+kv.first;if(!v.count(q))continue;
                auto he=height(p,q);
                vector<int>g;
                if(last){if(he>=0)continue;
                    bool ov=p==O||q==O;
                    for(auto d:shifts)if(p+d==O||q-d==O)ov=true;
                    if(false&&ov)continue;
                }else{
                    for(auto [d,x]:goals)if(he<height(O,d))g.push_back(x);
                    if(g.empty())continue;
                }
                int y=gate(p,q,kv.second);
                if(y==one)continue;
                if(last||g.size()==goals.size())cl({-vs[0],-v[q][1],y});
                else for(auto x:g)cl({-x,-vs[0],-v[q][1],y});
            }
        }
        if(!last){vector<int>g;for(auto a:goals)g.push_back(a.second);cl(g);}
    }
    int solve(){c.limit("conflicts",limit);return c.solve();}
    int find(){
        int tot=0;
        for(;;){
            int k=solve();if(k!=10)return k==20?tot:-tot-1;
            int count=0;
            for(auto [d,g]:goals)if(c.val(g)>0){
                int z=0,i=0;vector<int>w{-g};
                for(int u:word(O,d)){
                    if(c.val(u)>0){w.push_back(-u);z|=1<<i;}else w.push_back(u);
                    i++;
                }
                cl(w);
                assert(!lang[d][z]);lang[d][z]=1;count++;break;
            }
            assert(count);tot+=count;
            if(clock()>16*CLOCKS_PER_SEC)return -tot-1;
        }
    }
};
int main(int argc,char**argv){
    mode=atoi(argv[1]);depth=atoi(argv[2]);cap=atoi(argv[3]);order=atoi(argv[4]);dir=atoi(argv[5]);
    if(argc>6)w=h=atoi(argv[6]),b=w-1;
    if(argc>7)root=atoi(argv[7]);
    if(argc>8)limit=atoi(argv[8]);
    initialize();
    cout<<"types "<<lang.size()<<" bits "<<shifts.size()<<endl;
    for(int i=0;i<15;i++){
        Board s;
        int n=s.find();
        Board t(true);int a=t.solve();int c=0,r=0;
        for(auto &x:lang)for(int z:x.second)c+=!!z;
        cout<<"step "<<i<<" added "<<n<<" total "<<c<<" hit "<<a<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
        if(n<=0||a==10||clock()>11*CLOCKS_PER_SEC)break;
    }
}
