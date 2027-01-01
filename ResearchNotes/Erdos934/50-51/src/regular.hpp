#pragma once
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <tuple>
#include <utility>
#include <vector>
#include <stdexcept>
using namespace std;
using M=uint32_t;
using U=uint64_t;
M bit(int i){return M(1)<<i;}
M low(int n){return bit(n)-1;}
int sz(M v){return popcount(v);}
int fst(M v){return countr_zero(v);}
int get(M &v){int i=fst(v);v&=v-1;return i;}
void ensure(bool b){if(!b)throw logic_error("regular search invariant");}
struct Bits{
    M v;
    Bits begin()const{return *this;}
    Bits end()const{return {0};}
    int operator*()const{return fst(v);}
    bool operator!=(Bits w)const{return v!=w.v;}
    void operator++(){v&=v-1;}
};
constexpr int N=25;
struct G{
    M a[N]{};
    M operator[](int i)const{return a[i];}
    void put(int x,int y){
        ensure(x!=y&&x>=0&&x<N&&y>=0&&y<N&&!(a[x]&bit(y)));
        a[x]|=bit(y);a[y]|=bit(x);
    }
    void del(int x,int y){a[x]^=bit(y);a[y]^=bit(x);}
    M next(M s)const{M r=0;while(s)r|=a[get(s)];return r;}
    M ball(int x)const{return bit(x)|a[x]|next(a[x]);}
    bool short_ok(int lambda)const{
        for(int i=0;i<N;i++){
            M two=next(a[i]);
            if(two&a[i])return false;
            if(lambda<4)for(int j:Bits{two&low(i)})if(sz(a[i]&a[j])>lambda)return false;
        }
        return true;
    }
    bool distance(const G& over)const{
        M bad[N];
        for(int i=0;i<N;i++)bad[i]=low(N)^over.ball(i);
        for(int i=0;i<N;i++)for(int j:Bits{a[i]&low(i)}){
            M f=bad[i]&bad[j];
            for(int k:Bits{f})if(a[k]&f)return false;
        }
        return true;
    }
    bool emit()const{
        for(int i=0;i<N;i++)ensure(sz(a[i])==4);
        if(!distance(*this))return false;
        cout<<"hit 50 25";
        for(int i=0;i<N;i++)cout<<" "<<a[i];
        cout<<'\n';return true;
    }
};
// Lexicographic maximum upper triangle within degree classes.
// Each cell contains vertices with the same completed prefix.
struct Blocks{
    M group[20]{};
    int n=0;
    void put(M x){if(x)group[n++]=x;}
    M refine(int x,M nbr,Blocks &newer)const{
        M code=0;
        for(int i=0;i<n;i++){
            M s=group[i]&~bit(x),a=s&nbr,b=s^a;
            code=(code<<sz(s))|(low(sz(a))<<sz(b));
            newer.put(a);newer.put(b);
        }
        return code;
    }
};
struct Generate{
    int h,z,s,d,t,q,common;
    bool allow_triangles,allow_zero_single;
    int degree[20]{};
    Blocks initial;
    M rows[20]{};
    G g;
    U graphs=0;
    Generate(int zz,int ss,int dd,int tt,int qq,int L,bool triangle=false,bool zs=false):
        h(zz+ss+dd+tt+qq),z(zz),s(ss),d(dd),t(tt),q(qq),common(L),allow_triangles(triangle),allow_zero_single(zs){
        ensure(h<=20&&min({z,s,d,t,q})>=0);
        int i=0,goal=4;
        for(int size:{z,s,d,t,q}){
            initial.put(low(i+size)^low(i));
            for(int j=0;j<size;j++)degree[i++]=goal;
            goal--;
        }
    }
    bool larger(int i,int bound,const Blocks& b){
        if(i==bound)return false;
        M seen=0;
        for(int j:Bits{b.group[0]&low(bound)}){
            bool twins=false;
            for(int k:Bits{seen})if(!((g[k]^g[j])&~(bit(k)|bit(j))))twins=true;
            if(twins)continue;
            seen|=bit(j);
            Blocks nb;
            M row=b.refine(j,g[j],nb);
            if(row>rows[i]||(row==rows[i]&&larger(i+1,bound,nb)))return true;
        }
        return false;
    }
    virtual bool allowing(int,int){return true;}
    virtual bool complete_row(int){return true;}
    virtual void handle(){}
    void finish(int x,const Blocks &b,int i,int k,M selected){
        if(!k){
            if(!allow_triangles&&(g.next(selected)&g[x]))return;
            for(int y:Bits{selected})g.put(x,y);
            bool good=true;
            if(common<4)for(int u:Bits{bit(x)|selected}){
                for(int v:Bits{g.next(g[u])&~bit(u)})if(sz(g[u]&g[v])>common)good=false;
                if(!good)break;
            }
            if(good&&complete_row(x)){
                Blocks nb;
                rows[x]=b.refine(x,g[x],nb);
                if(!larger(0,x+1,initial))gen(x+1,nb);
            }
            for(int y:Bits{selected})g.del(x,y);
            return;
        }
        for(int j=i;j<b.n;j++){
            M group=b.group[j]&~bit(x);
            if(!group)continue;
            int y=fst(group);
            if(sz(g[y])>=degree[y])continue;
            if(x<z&&y<z+(!allow_zero_single?s:0))continue;
            if(!allowing(x,y))continue;
            M part=0;
            for(int a=1;group&&a<=k;a++){
                part|=bit(get(group));
                finish(x,b,j+1,k-a,selected|part);
            }
        }
    }
    void gen(int x,const Blocks& b){
        if(x==h||!degree[x]){
            graphs++;handle();return;
        }
        ensure(x==fst(b.group[0]));
        finish(x,b,0,degree[x]-sz(g[x]),0);
    }
    void run(){gen(0,initial);}
};

