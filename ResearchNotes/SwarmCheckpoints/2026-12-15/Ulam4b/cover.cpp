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
            if(k>0 && z+2<W && t+1<H)
                rule(x,{pos(k,z,t+1),pos(k,z+1,t+1),pos(k,z+2,t+1),pos(k-1,z,t)});
            if(k<K && z>=2 && t>=1)
                rule(y,{N+pos(k,z,t-1),N+pos(k,z-1,t-1),N+pos(k,z-2,t-1),N+pos(k+1,z,t)});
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

#include <chrono>
#include <numeric>
#include <memory>
struct Matrix {
    int nr,nw;
    vector<vector<unsigned char>> C;
    vector<int> W,R;
    Matrix(int h,int ll=16):nr(528+ll),nw(0) {
        for(int r=0;r<528;r++)R.push_back(r);
        for(int r=h-1-ll;r<h-1;r++)R.push_back(r);
        for(int w=320;w<352;w++)W.push_back(w);
        for(int w=h-40;w<=h+128;w++)W.push_back(w);
        for(int w=h+320;w<h+352;w++)W.push_back(w);
        nw=W.size(); C.assign(nw,vector<unsigned char>(nr,0));
    }
    int missing(int cap=2){
        int n=0;
        for(auto &row:C)for(auto x:row)n+=x<cap;
        return n;
    }
};
// One query covers all identical pairs of local words and may cover others
// if the returned unsatisfiable subinstance needs only part of the boundary.
using Sign=vector<int>;
struct Class {
    vector<int> idx;
    Sign assignment;
};
struct Rect {
    vector<Class> a,b;
    Grid &g;
    Matrix &m;
    long trials=0,positive=0,timeout=0,bulk=0;
    Rect(Grid &grid, Matrix &matrix, Data &d,int z0):g(grid),m(matrix){
        for(int e=0;e<2;e++){
            map<Sign,vector<int>> groups;
            for(int i=0;i<(e?m.nr:m.nw);i++){
                auto v=d.mask(g,e?400:m.W[i],e?m.R[i]:1,z0,0,15);
                Sign u;
                for(int x:v)if((abs(x)>g.N)==e)u.push_back(x);
                groups[u].push_back(i);
            }
            for(auto &kv:groups)(e?b:a).push_back(Class{kv.second,kv.first});
        }
    }
    void mark(int i,int j,int bit){
        for(int u:a[i].idx)for(int v:b[j].idx)m.C[u][v]|=bit;
    }
    bool needed(int i,int j,int bit){
        for(int u:a[i].idx)for(int v:b[j].idx){
            auto c=m.C[u][v];
            if((c&bit)==0 && (c&(c-1))==0)return true;
        }
        return false;
    }
    static vector<int> matching(vector<Class>& cc,vector<int>& which){
        vector<int> out;
        for(int i=0;i<(int)cc.size();i++){
            bool yes=true;
            for(int p:which)if((cc[i].assignment[abs(p)-1]>0)!=(p>0)){yes=false;break;}
            if(yes)out.push_back(i);
        }
        return out;
    }
    void run(int bit,int cutoff, double timelimit,int mx=10000000){
        auto start=clock();
        vector<int> neededA,neededB;
        vector<int> pos(2*g.N+1);
        for(auto h:{&a,&b}){
            auto &r=(*h)[0].assignment;
            for(int j=0;j<(int)r.size();j++) pos[abs(r[j])]=j+1;
        }
        int j=0;
        for(;j<(int)b.size();j++){
            for(int i=0;i<(int)a.size();i++){
                if(!needed(i,j,bit))continue;
                trials++;
                auto v=b[j].assignment;v.insert(v.end(),a[i].assignment.begin(),a[i].assignment.end());
                int s=g.check(v,cutoff,true);
                if(s==20){
                    positive++;
                    neededA.clear();neededB.clear();
                    for(int x:v)(abs(x)<=g.N?neededA:neededB).push_back(pos[abs(x)]*(x>0?1:-1));
                    auto I=matching(a,neededA),J=matching(b,neededB);
                    assert(find(I.begin(),I.end(),i)!=I.end());
                    assert(find(J.begin(),J.end(),j)!=J.end());
                    for(int x:I)for(int y:J)mark(x,y,bit);
                    bulk+=int(I.size()*J.size());
                }else if(s==0)timeout++;
                if(trials>=mx||double(clock()-start)/CLOCKS_PER_SEC>timelimit)goto end;
            }
        }
        end:
        cout<<"W="<<g.W<<" H="<<g.H<<" classes="<<a.size()<<"x"<<b.size()<<" through="<<j<<" queries="<<trials<<" unsat="<<positive<<" timeout="<<timeout<<" coalesced="<<bulk<<" cpu="<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
    }
};
int main(int argc,char**argv){
    if(argc<8) return 1;
    int h=1024,K=atoi(argv[1]),W=atoi(argv[2]),H=atoi(argv[3]),cap=atoi(argv[4]),z0=atoi(argv[5]),limit=atoi(argv[6]),maxtime=atoi(argv[7]);
    Matrix m(h); Data d(h); Grid g(W,H,K,cap);
    int bit=1;
    for(;z0+W<=125;z0+=W,bit*=2){
        Rect r(g,m,d,z0);
        r.run(bit,limit,maxtime);
        int miss=0,zero=0;
        for(auto &row:m.C)for(auto v:row){
            if(v==0)zero++;
            if(!(v&(v-1)))miss++;
        }
        cout<<"zero="<<zero<<" <2="<<miss<<" / "<<m.nw*m.nr<<endl;
        if(argc==8||bit>=128)break;
    }
}
