// Experimental local obstruction search for the four-delay recurrence.
// Only the integer calculation is delegated to the local SAT solver.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <map>
#include <vector>
#include <set>
#include <string>
#include <cadical.hpp>
using namespace std;
struct Grid {
    int W,H,K,N,cap;
    CaDiCaL::Solver solver;
    Grid(int w,int h,int k,int c):W(w),H(h),K(k),N(W*H*(K+1)),cap(c){
        solver.configure("plain");
        solver.set("quiet",1);
        int last=0;
        for(int k=0;k<=K;k++) for(int z=0;z<W;z++) for(int t=0;t<H;t++){
            int x=pos(k,z,t),y=x+N;
            if(cap){
                int v=2*N+x;
                clause({-x,-y,v});
                if(last){
                    clause({-last,v});
                    clause({-last,-x,-y});
                }
                last=v;
            }else clause({-x,-y});
            if(k>0 && z>=2 && t>=1)
                rule(x,{pos(k,z,t-1),pos(k,z-1,t-1),pos(k,z-2,t-1),pos(k-1,z,t)});
            if(k<K && z+2<W && t+1<H)
                rule(y,{N+pos(k,z,t+1),N+pos(k,z+1,t+1),N+pos(k,z+2,t+1),N+pos(k+1,z,t)});
        }
    }
    int pos(int k,int z,int t){return 1+(k*W+z)*H+t;}
    void clause(initializer_list<int> x){for(int a:x)solver.add(a);solver.add(0);}
    void rule(int v,array<int,4> x){
        clause({-v,x[0],x[1],x[2],x[3]});
        for(int i=0;i<4;i++){
            for(int j=0;j<i;j++)clause({-v,-x[i],-x[j]});
            solver.add(v);
            for(int j=0;j<4;j++)solver.add(j==i?-x[j]:x[j]);
            solver.add(0);
        }
    }
    int check(vector<int> &s,int limit=2000,bool core=false){
        for(int a:s)solver.assume(a);
        if(limit>=0)solver.limit("conflicts",limit);
        int r=solver.solve();
        if(r==20 && core) s.erase(remove_if(s.begin(),s.end(),[&](int a){return !solver.failed(a);}),s.end());
        return r;
    }
    void dump(vector<int> v){
        sort(v.begin(),v.end(),[](int a,int b){return abs(a)<abs(b);});
        for(int a:v){
            int d=(abs(a)-1)%N;
            cout<<(abs(a)>N?'g':'f')<<d/(W*H)<<"("<<d/H%W<<","<<d%H<<")"<<(a<0?'-':'+')<<" ";
        }
        cout<<endl;
    }
};
struct Data {
    int h,b,T;vector<uint8_t> f;
    Data(int a,int width=260):h(a),b(h-1),T(2*b*b+b-2),f(T+(width+3)*b+16) {
        f[0]=1;
        for(int i=1;i<(int)f.size();i++){
            int n=0;
            for(int a:{2,b+2,2*b+2,T})if(i>=a)n+=f[i-a];
            f[i]=n==1;
        }
    }
    vector<int> mask(Grid& g,int w,int r,int z0,int t0=0,int flags=7){
        vector<int> out;
        for(int z=0;z<g.W;z++)for(int t=0;t<g.H;t++){
            int i=b*(w-z-z0)-2*(t+t0),j=b*(z+z0)+2*(r+t+t0);
            assert(i>=0&&i<T&&j>=0&&j+T<(int)f.size());
            if((flags&1)||f[i])out.push_back(g.pos(0,z,t)*(f[i]?1:-1));
            if((flags&2)||f[j+T])out.push_back((g.pos(g.K-1,z,t)+g.N)*(f[j+T]?1:-1));
            if(flags&4)if((flags&8)||f[j])out.push_back((g.pos(g.K,z,t)+g.N)*(f[j]?1:-1));
        }
        return out;
    }
};


int main(int argc,char**argv){
    if(argc<10)return 1;
    int h=atoi(argv[1]),K=atoi(argv[2]),W=atoi(argv[3]),lo=atoi(argv[4]),lim=atoi(argv[5]),L=atoi(argv[6]),R=atoi(argv[7]),m=atoi(argv[8]),pin=atoi(argv[9]);
    int b=h-1,H=h;
    Grid g(W,H,K,0);Data data(h);
    auto var=[&](int k,int z,int t){return g.pos(k,z-lo,t);};
    auto v=[&](int k,int z,int t){return g.N+var(k,z,t);};
    int hi=lo+W;
    for(int k=0;k<=K;k++)for(int z=lo;z<hi;z++){
        if(z+2<hi){
            for(int x:{0,g.N}){
                int a=var(k,z,b)+x,d=var(k,z+2,0)+x;
                g.clause({a,-d});g.clause({-a,d});
            }
        }
        for(int t=0;t<=b;t++){
            int i=k*data.T+z*b+2*t;
            if(k<=pin)g.clause({(i>=0&&data.f.at(i)?1:-1)*var(k,z,t)});
            if(k==0 && z>=0 && z<0)g.clause({-v(k,z,t)});
        }
    }

    for(int k=L;k<=R;k++){
        vector<int>v0;
        for(int z=0;z<m;z++)for(int t=0;t<b;t++)v0.push_back(v(k,z,t));
        for(int x:v0)g.solver.add(x);g.solver.add(0);
    }
    vector<int>s;
    int r=g.check(s,lim);
    cout<<h<<" K"<<K<<" W"<<W<<" z"<<L<<"-"<<R<<" m"<<m<<" lo"<<lo<<" : "<<(r==10?"sat":r==20?"unsat":"?")<< " t"<<double(clock())/CLOCKS_PER_SEC<<endl;
    if(r==10&&argc>10){
        for(int k=0;k<=K;k++){
            for(int z=lo;z<hi;z++){
                int count=0;for(int t=0;t<b;t++)count+=g.solver.val(v(k,z,t))>0;
                if(argc==11)cout<<count<<" ";
                else{
                    cout<<k<<" "<<z<<" ";
                    for(int t=0;t<b;t++)cout<<".abX"[(g.solver.val(var(k,z,t))>0)+2*(g.solver.val(v(k,z,t))>0)];
                    cout<<endl;
                }
            }
            cout<<endl;
        }
    }
}
