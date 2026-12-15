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
    if(argc<10) return 1;
    int h=atoi(argv[1]),K=atoi(argv[2]),W=atoi(argv[3]),H=atoi(argv[4]),z0=atoi(argv[5]),t0=atoi(argv[6]),limit=atoi(argv[7]),pin=atoi(argv[8]),low=atoi(argv[9]);
    Data d(h); Grid g(W,H,K,0);
    auto F=[&](int k,int a,int c){return g.pos(k,a-z0,c-t0);};
    auto G=[&](int k,int a,int c){return F(k,a,c)+g.N;};
    for(int z=z0;z<z0+W;z++)for(int t=t0;t<t0+H;t++){
        for(int k=0;k<=pin;k++){
            int i=k*d.T+z*d.b+2*t;
            assert(i<(int)d.f.size());
            g.clause({F(k,z,t)*(i>=0&&d.f[i]?1:-1)});
        }
        if(z>=0&&z<low) g.clause({-G(0,z,t)});
    }
    for(int k,z,t,r;cin>>k>>z>>t>>r;){
        cout<<"G("<<k<<","<<z<<","<<t<<"): ";
        for(int t1=t;t1<t+r;t1++){
            assert(z>=z0&&z<z0+W&&t1>=t0&&t1<t0+H&&k<=K);
            vector<int> v={G(k,z,t1)};
            int s=g.check(v,limit);
            cout<<(s==20?'x':s==10?'.':'?');
            if(argc>10 && s==10){
              cout<<endl;
              for(int a=t0;a<t0+H;a++){
                for(int j=0;j<=K;j++){
                    for(int i=z0;i<z0+W;i++)cout<<".abX"[(g.solver.val(F(j,i,a))>0)+2*(g.solver.val(G(j,i,a))>0)];
                    cout<<" ";
                }
                cout<<endl;
              }
            }
        }
        cout<<endl;
    }
}
