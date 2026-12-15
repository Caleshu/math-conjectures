// Diagnostic only. Exact GF(2) linear-span refinement of erasure.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using Word=vector<int>; using Mask=uint32_t;
void toggle(Word& w,const Word& y){
    if(y.empty())return;if(w.empty()){w=y;return;}
    Word z;z.reserve(w.size()+y.size());
    set_symmetric_difference(w.begin(),w.end(),y.begin(),y.end(),back_inserter(z));w.swap(z);
}
Mask valid=0;
map<Mask,vector<int>>cache;
const vector<int>& extra(Mask m){
    if(cache.count(m))return cache[m];
    vector<int>& a=cache[m];
    Mask sol=valid;
    for(int i=1;i<32;i++)if(m>>i&1)
       for(int x=1;x<32;x++)if(__builtin_parity(x&i))sol&=~(1u<<x);
    for(int i=1;i<32;i++)if(!(m>>i&1)){
        bool v=true;
        for(int x=1;x<32;x++)if((sol>>x&1)&&__builtin_parity(x&i)){v=false;break;}
        if(!v)continue;
        a.push_back(i);Mask u=m;
        for(int j=0;j<32;j++)if(u>>j&1)m|=1u<<(i^j);
    }
    return a;
}
struct Board{
    int b,T,N,L,rank,cap,mode; size_t nw;
    vector<Word>a;
    vector<uint64_t> hash;
    vector<int>D;
    vector<unsigned char> f,known;
    Board(int h,int w,int add,int l,int mode0,int off):b(h-1),T(b*2*h-b-2),N(w*T),L(N+add*T),rank(0),cap(l),mode(mode0),a(L),hash(L),D({0,2,b+2,2*h,T}),f(N+off*T+1),known(L){
        f[0]=1;
        for(int i=1;i<(int)f.size();i++){
           int s=0;for(int d:D)if(d&&i>=d)s+=f[i-d];f[i]=s==1;
        }
        for(int j=0;j<L;j++)if(j<N&&f[j+off*T])known[j]=1,rank++;
        else a[j]={j};
    }
    Word reduce(Word x){
        Word y;
        while(!x.empty()){
          int j=x.back();
          if(!a[j].empty()&&a[j].back()==j){x.pop_back();y.push_back(j);}
          else {x.pop_back();toggle(x,a[j]);}
          if(x.size()+y.size()>(size_t)cap)return Word{-1};
        }
        reverse(y.begin(),y.end());
        return y;
    }
    Word sum(int j,int k){
       Word v;
       for(int i=0;i<5;i++)if(k>>i&1)toggle(v,a[j+D[i]]);
       return v;
    }
    bool add(Word w){
        w=reduce(w);if(w.empty()||w[0]<0)return false;
        int p=w.back(); w.pop_back();
        a[p]=w;rank++;return true;
    }
    int pass(){
        int old=rank;uint64_t seed=1;
        nw=0;
        for(int j=0;j<L;j++){
           if(a[j].empty())continue;
           if(a[j].back()==j){seed^=seed<<13;seed^=seed>>7;seed^=seed<<17;hash[j]=seed;}
           else{auto r=reduce(a[j]);if(r.empty()||r[0]>=0)a[j]=r;uint64_t u=0;for(int i:a[j])u^=hash[i];hash[j]=u;}
           nw+=a[j].size();
        }
        for(int i=0;i<L-T;i++){
            int j=(mode&1)?L-T-1-i:i;
            if((mode&2)&&i%7==0)continue;
            Mask m=1;uint64_t h[32]={};
            for(int k=1;k<32;k++){
              h[k]=h[k&(k-1)]^hash[j+D[__builtin_ctz(k)]];
              if(!h[k]&&sum(j,k).empty())m|=1u<<k;
            }
            for(int k:extra(m))add(sum(j,k));
        }
        return rank-old;
    }
    void run(int dbg){
        for(int x=0;x<80;x++){
           int delta=pass(),cur=0,mx=0,cnt=0;
           for(auto&w:a){ if(w.empty()){cnt++;mx=max(mx,++cur);}else cur=0;}
           if(!delta||mx>=T||dbg||x==79||clock()>20*CLOCKS_PER_SEC){
              cout<<"h="<<b+1<<" N="<<N/T<<" L="<<L/T<<" pass="<<x<<" delta="<<delta<<" rank "<<rank<<"/"<<L<<" zeros "<<cnt<<" best "<<mx<<"/"<<T<<" words "<<nw<<" cpu "<<1.*clock()/CLOCKS_PER_SEC<<endl;
           }
           if(!delta||mx>=T||clock()>20*CLOCKS_PER_SEC)return;
        }
    }
};
int main(int argc,char**argv){
 for(int x=0;x<32;x++)if((x&1)==(__builtin_popcount(x>>1)==1))valid|=1u<<x;
 int h=atoi(argv[1]),l=atoi(argv[2]),r=atoi(argv[3]),e=atoi(argv[4]),m=argc>5?atoi(argv[5]):0,d=argc>6?atoi(argv[6]):0,f=argc>7?atoi(argv[7]):0;
 for(int k=l;k<=r;k++){Board v(h,k,e,512,m,f);v.run(d);if(clock()>19*CLOCKS_PER_SEC)break;}
}
