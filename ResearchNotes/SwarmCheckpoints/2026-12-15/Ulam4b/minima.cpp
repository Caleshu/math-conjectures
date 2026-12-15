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
#include <string>
using I=long long;
struct Field:Solver {
    struct Entry {
        Pt d;
        vector<pair<I,int>> events;
        I h=0;
        int query=0;
    };
    int h,b,T0,limit;
    map<Pt,int> f,g;
    vector<Entry> E;
    I value(Pt p){return I(p.k)*T0+b*p.z+2*p.t;}
    int nquery=0,u=0,s=0,tm=0;
    Field(int w,int z,int k,int r,int mode,int maxc,int root,int h1=128):h(h1),b(h-1),T0(2*b*b+b-2),limit(maxc){
        c.set("quiet",1);c.configure("plain");
        for(int a=-k;a<=k;a++)for(int j=-z;j<=z;j++)for(int i=-w;i<=w;i++){
            Pt q{a,i+j,j};
            f[q]=add();g[q]=add();
            cl({-f[q],-g[q]});
        }
        cl({f[O]});
        vector<Pt> points;for(auto kv:f)points.push_back(kv.first);
        for(Pt q:points)for(int dir:{-1,1}){
            auto &a=dir==-1?f:g;
            vector<int> parents;
            for(Pt d:D)if(a.count(q+d*dir))parents.push_back(a[q+d*dir]);
            if(parents.size()!=4)continue;
            if(dir==-1 && root && !(O<q)){
                int v=add();
                for(Pt i:points)if(i<q)cl({-v,-f[i]});
                parents.push_back(v);
            }
            exact(a[q],parents);
        }
        vector<int> F(8*T0+1,0);F[0]=1;
        for(int i=1;i<int(F.size());i++){
            int s=0;for(int v:{2,b+2,2*b+2,T0})if(v<=i)s+=F[i-v];F[i]=s==1;
        }
        set<Pt> ds{O};
        for(int j=0;j<r;j++){
            auto prev=ds;
            for(auto a:prev)for(Pt b:D)for(int q:{1,-1}){
                if(q<0&&mode==1)continue;
                ds.insert(a+b*q);
            }
        }
        ds.erase(O);
        for(Pt d:ds){
            if(mode==2&&d<O)continue;
            if(!g.count(d))continue;
            Entry e;e.d=d;e.query=g.at(d);e.h=0;
            if(root!=0)for(;e.h<T0&&(!F[e.h]||(e.h+value(d)>=0&&F[e.h+value(d)]));e.h++);int last=0;
            for(Pt p:points){
                if(!g.count(p+d))continue;
                int v=add();
                cl({-f.at(p),-g.at(p+d),v});
                if(last)cl({-last,v});
                e.events.push_back({value(p),v});last=v;
            }
            E.push_back(e);
        }
        printf("v %d offsets %zu\n",n,E.size());
    }
    I advance(Entry &e,I top){
        I p=e.h;
        vector<pair<int,I>> queries;
        while(p<top){
            c.assume(e.query);
            queries.clear();
            for(Entry &d:E){
                auto it=lower_bound(d.events.begin(),d.events.end(),make_pair(d.h-p,0));
                if(it==d.events.begin())continue;
                auto a=*(--it);c.assume(-a.second);queries.push_back({-a.second,d.h-a.first});
            }
            c.limit("conflicts",limit);
            int r=c.solve();nquery++;
            if(r!=20){if(!r)tm++;else s++;break;}
            u++;
            I m=top;for(auto a:queries)if(c.failed(a.first))m=min(m,a.second);
            assert(m>p);
            p=m;
        }
        return p;
    }
    void run(int rounds,int debug){
        int m=0;
        for(int j=0;j<rounds;j++){
            I top=4096LL*T0;
            int changed=0;
            for(int i=0;i<int(E.size());i++){
                auto &e=E[i];I h=advance(e,top);
                if(h!=e.h){e.h=h;changed++;}
            }
            m++;int big=0;
            I mx=0;
            for(auto &e:E){
                if(e.h>=top)big++;
                if(mx<e.h+min(0LL,value(e.d)))mx=e.h+min(0LL,value(e.d));
            }
            if(!changed||j<6||j%20==19||j==rounds-1||clock()>10*CLOCKS_PER_SEC){
                printf("%d ch %d high %lld inf %d s %d u %d unk %d ",m,changed,mx,big,s,u,tm);
                for(Pt d:D)for(auto &e:E)if(e.d==d)printf("%lld ",e.h);
                printf(" cpu %.2f\n",double(clock())/CLOCKS_PER_SEC);fflush(stdout);
            }
            if(changed==0||clock()>10*CLOCKS_PER_SEC)break;
        }
        if(debug)for(auto &e:E)if(debug>1||e.h+min(0LL,value(e.d))>0)printf("(%d,%d,%d) %lld\n",e.d.k,e.d.z,e.d.t,e.h);
    }
};
int main(int argc,char **argv){
    if(argc<6)return 1;
    int w=atoi(argv[1]),r=atoi(argv[2]),mode=atoi(argv[3]),root=atoi(argv[4]),maxc=atoi(argv[5]);
    Field s(w,w,w-1,r,mode,maxc,root);
    s.run(argc>6?atoi(argv[6]):100,argc>7?atoi(argv[7]):0);
}
