// Binomial-basis products for 15 independent integer multiplicities.
// Each coefficient of a product at a multiset M sums over two submultisets
// whose union covers M. Distinguishing repeated entries supplies multiplicity.
#pragma once
#include "sparse_rank.hpp"
#include <bitset>
#include <map>
#include <unordered_map>
#include <functional>
using A15=array<int,7>;
static int bc[32][10],offset[9],Nmono;
static inline int pop(int x){return __builtin_popcount(x);}
struct Mono15{
  int mask=0,code=0,len=0;
  array<int,7> prev{};
  int a0=0,a1=0,b1=0;
  int sig=0;
};
static vector<Mono15> mon;
struct IPair{uint16_t i,j;};
static vector<IPair> prod;
static int signatures[3876]; // indexed by multiset of <=4 outside vertices
static vector<int> sigs; // signature stores bitset of obtainable terminal images
static int indexsig[1<<16],extendSig[1<<16][16];
static vector<IPair> relation33[7],relation24[7];
static int subindex(const A15&a,int mask){
  int w=0,r=0;
  for(int t=mask;t;t&=t-1){
    int j=__builtin_ctz(t);++w;r+=bc[a[j]+w-2][w];
  }
  return offset[w]+r;
}
static int transpose4(int bit,int typ){
  int out=0;
  for(int x=bit;x;x&=x-1){
    int m=__builtin_ctz(x);
    for(int y=typ&~m;y;y&=y-1)out|=1<<(m|(y&-y));
  }
  return out;
}
static void genmons(int w,int i,int lo,A15 a){
  if(i<w){for(int t=lo;t<=15;t++){a[i]=t;genmons(w,i+1,t,a);}return;}
  int m=(1<<w)-1,id=subindex(a,m);
  Mono15& g=mon[id];g.len=w;
  int sig=1;
  for(int j=0;j<w;j++){
    g.mask|=1<<(a[j]-1);
    g.code=g.code*16+a[j];
    g.prev[j]=subindex(a,m^(1<<j));
    if(w<=4)sig=transpose4(sig,a[j]);
  }
  if(w<=4){
    if(indexsig[sig]<0){indexsig[sig]=sigs.size();sigs.push_back(sig);}
    g.sig=sig;signatures[id]=indexsig[sig];
  }
}
static void init15(){
  for(int n=0;n<32;n++){
    bc[n][0]=1;
    for(int k=1;k<=min(n,9);k++)bc[n][k]=bc[n-1][k]+bc[n-1][k-1];
  }
  for(int w=0;w<=7;w++)offset[w+1]=offset[w]+bc[14+w][w];
  Nmono=offset[8];assert(Nmono==170544&&offset[5]==3876);
  fill(indexsig,indexsig+(1<<16),-1);
  mon.resize(Nmono);
  for(int w=0;w<=7;w++)genmons(w,0,1,A15{});
  for(int w=0;w<=6;w++)for(int i=0;i<(1<<w);i++)for(int j=0;j<(1<<w);j++){
    if((i|j)!=(1<<w)-1)continue;
    if(pop(i)<=3&&pop(j)<=3)relation33[w].push_back({(uint16_t)i,(uint16_t)j});
    if(pop(i)<=2&&pop(j)<=4)relation24[w].push_back({(uint16_t)i,(uint16_t)j});
  }
  for(int i=0;i<offset[7];i++){
    Mono15& g=mon[i];
    A15 a;int q=g.code;
    for(int j=g.len-1;j>=0;j--){a[j]=q%16;q/=16;}
    int ids[64];
    for(int z=0;z<(1<<g.len);z++)if(pop(z)<=4)ids[z]=subindex(a,z);
    g.a0=(int)prod.size();
    for(auto p:relation33[g.len])prod.push_back({(uint16_t)ids[p.i],(uint16_t)ids[p.j]});
    g.a1=(int)prod.size();
    for(auto p:relation24[g.len])prod.push_back({(uint16_t)ids[p.i],(uint16_t)ids[p.j]});
    g.b1=(int)prod.size();
  }
  assert(sigs.size()<128);
}
struct Certificate15{
  ll lo3[3876]={},hi2[3876]={},hi4[3876]={};
  ll D[54264]={}; // C(21,6)
  int bad=0,reason=0;
  unsigned long long checked=0;
  bool test(int r,int active,bool stop=true){
    bad=reason=0;bool allpos=true;
    for(int i=0;i<offset[7];i++){
      auto &g=mon[i];if(g.mask&~active)continue;
      ll x=0,y=0;
      for(int j=g.a0;j<g.a1;j++)x+=lo3[prod[j].i]*lo3[prod[j].j];
      for(int j=g.a1;j<g.b1;j++)y+=hi2[prod[j].i]*hi4[prod[j].j];
      D[i]=3*x-4*y;ll z=(r-3+g.len)*D[i]-4*y;
      if(D[i]<0)allpos=false;
      for(int j=0;j<g.len;j++)z+=D[g.prev[j]];
      checked++;
      if(z<0){bad=g.code;reason=1;if(stop)return false;}
    }
    if(!allpos){
      for(int i=offset[7];i<Nmono;i++){
        auto &g=mon[i];if(g.mask&~active)continue;
        ll z=0;for(int j=0;j<7;j++)z+=D[g.prev[j]];
        checked++;
        if(z<0){bad=g.code;reason=2;if(stop)return false;}
      }
    }
    return !reason;
  }
};
static Certificate15 ctr;
