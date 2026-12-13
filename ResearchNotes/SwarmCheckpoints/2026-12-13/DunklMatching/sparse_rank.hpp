// Exact sparse ranks, keeping all rows not containing vertex zero.
// On products of differences evaluation at x_0=0 is injective by translation.
#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <numeric>
#include <string>
#include <thread>
#include <utility>
#include <vector>
using namespace std;
using ll=long long;
using Poly=array<ll,5>;
static double fraction=.03;
static double cpu(){return clock()/(double)CLOCKS_PER_SEC;}
static auto origin=chrono::steady_clock::now();
static double wall(){return chrono::duration<double>(chrono::steady_clock::now()-origin).count();}
static void pace(){
  static double prev=0,pw=0;double start=cpu();
  if(start<prev+.010)return;
  double lag=(start-prev)/fraction-(wall()-pw);
  if(lag>0)this_thread::sleep_for(chrono::duration<double>(lag));
  prev=cpu();pw=wall();
}
struct Graph{
  int n=0;int adj[20]={};
  void edge(int u,int v){assert(u!=v&&u>=0&&v>=0&&u<n&&v<n);adj[u]|=1<<v;adj[v]|=1<<u;}
  int rank1()const{
    int r=n;
    for(int S=(1<<n)-1;S;){
      int q=S&-S;S-=q;--r;
      while(q){int nb=adj[__builtin_ctz(q)]&S;q=(q&(q-1))|nb;S-=nb;}
    }
    return r;
  }
};
static ll nmat=0,columns=0,reductions=0,maxval=0;
struct Elem {int row,coef;};
constexpr int NR=1<<19;
struct ExactSpace{
  vector<Elem> piv[NR];
  vector<int> touched;
  vector<Elem> v,w;
  void clear(){for(int row:touched)piv[row].clear();touched.clear();}
  void add(const Elem* col,int len){
    ++columns;v.assign(col,col+len);
    sort(v.begin(),v.end(),[](Elem x,Elem y){return x.row>y.row;});
    while(!v.empty()){
      int r=v[0].row;
      auto &p=piv[r];
      if(p.empty()){
        touched.push_back(r);
        p=v;return;
      }
      reductions++;
      ll a=p[0].coef,b=v[0].coef;
      if(abs(a)>1&&abs(b)>1){
        ll g=gcd(a,b);a/=g;b/=g;
      }
      // All input coefficients have absolute value at most 10^9, hence all
      // products and differences fit in int64_t. Abort on an oversized
      // reduced coefficient. A failed computation never counts as a pass.
      w.clear();int i=1,j=1;ll mx=0;
      while(i<(int)v.size()||j<(int)p.size()){
        int u=i<(int)v.size()?v[i].row:-1,t=j<(int)p.size()?p[j].row:-1;
        int row=max(u,t);ll c=0;
        if(u==row)c+=a*v[i++].coef;
        if(t==row)c-=b*p[j++].coef;
        if(c){
          assert(abs(c)<=1000000000LL);mx=max(mx,abs(c));
          w.push_back({row,(int)c});
        }
      }
      maxval=max(maxval,mx);
      if(mx>1&&w.size()>0&&abs(w[0].coef)>1){
        int g=abs(w[0].coef);for(auto &e:w){g=gcd(g,e.coef);if(g==1)break;}
        if(g>1)for(auto &e:w)e.coef/=g;
      }
      v.swap(w);
    }
  }
};
static ExactSpace ES;
static int cap[5],chooseSmall[21][21];
static int chooseInt(int n,int k){
  if(k<0||n<k)return 0;
  int x=1;for(int i=1;i<=k;i++)x=x*(n+1-i)/i;return x;
}
static void enumerateAll(const Graph &G,int available,int k,const Elem *v,int len,Poly& h,int top){
  if(k>=2&&h[k]<cap[k]){
    int old=(int)ES.touched.size();
    ES.add(v,len);
    h[k]+=(int)ES.touched.size()-old;
  }
  if(k==top)return;
  bool needed=false;
  for(int j=max(2,k+1);j<=top;j++)if(h[j]<cap[j]){needed=true;break;}
  if(!needed)return;
  for(int S=available;S;S&=S-1){
    int u=__builtin_ctz(S),rem=S&(S-1);
    for(int x=G.adj[u]&rem;x;x&=x-1){
      int b=x&-x;
      Elem z[16];int n=0;
      for(int j=0;j<len;j++){
        z[n++]={v[j].row|(b>>1),v[j].coef};
        if(u)z[n++]={v[j].row|(1<<(u-1)),-v[j].coef};
      }
      enumerateAll(G,rem^b,k+1,z,n,h,top);
    }
  }
}
static Poly hilbert(const Graph &G,int top=4){
  assert(G.n>=0&&G.n<=20&&top<=4);nmat++;ES.clear();
  Poly h={1,G.rank1(),0,0,0};
  for(int k=2;k<=top;k++)cap[k]=2*k<=G.n?chooseInt(G.n,k)-chooseInt(G.n,k-1):0;
  Elem one={0,1};
  enumerateAll(G,(1<<G.n)-1,0,&one,1,h,top);return h;
}
static inline Poly timesT(const Poly &a){
  return Poly{0,a[0],a[1],a[2],a[3]};
}
static inline void addp(Poly &a,const Poly &b,int scale=1){for(int j=0;j<5;j++)a[j]+=scale*b[j];}
