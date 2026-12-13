// Exact Bressoud–Goulden certificate; build: c++ -std=c++17 -O3 this_file.cpp -o check
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;
struct Z {
  array<uint64_t,8> w{};
  Z(int s=0) {if(s<0) w.fill(UINT64_MAX); w[0]=uint64_t(s);}
  Z& operator+=(const Z& b){bool c=0; for(int i=0;i<8;++i){uint64_t x,y; bool d=__builtin_add_overflow(w[i],b.w[i],&x); c=__builtin_add_overflow(x,uint64_t(c),&y)|d;w[i]=y;} return *this;}
  Z& operator-=(const Z& b){bool c=0; for(int i=0;i<8;++i){uint64_t x,y; bool d=__builtin_sub_overflow(w[i],b.w[i],&x); c=__builtin_sub_overflow(x,uint64_t(c),&y)|d;w[i]=y;} return *this;}
  bool neg()const{return w[7]>>63;}
  bool pos()const{if(neg())return false;for(auto x:w)if(x)return true;return false;}
  bool operator<(const Z& b)const {if(neg()!=b.neg())return neg();for(int i=7;i>=0;--i)if(w[i]!=b.w[i])return w[i]<b.w[i];return false;}
};
using P=vector<Z>;
Z at(const P& p,int t){return t>=0&&t<int(p.size())?p[t]:Z();}
P mul_ratio(const P& p,int a,int b){assert(int(p.size())+a-b>0);P y(p);y.resize(int(p.size())+a-b);for(int t=a;t<int(y.size());++t)y[t]-=p[t-a];for(int t=b;t<int(y.size());++t)y[t]+=y[t-b];return y;}
P init(int n){P p={1,-1};for(int j=1;j<=n;++j){p=mul_ratio(p,2*j,2);p=mul_ratio(p,2*j-1,1);}return p;}
bool envelope(int n,P p,int max_neighbors=3,int removed_degree=0){
  const int N=2*n*n+max_neighbors+3-removed_degree;P lo(N),hi(N),cu(N);
  for(int k=0;k<=n;++k){const int r=min(max_neighbors,n-k),D=p.size()+3*r;P l(D),u(D),v(D+1);
    for(int t=0;t<=D;++t){
      Z x=at(p,t), d=x;d-=at(p,t-1);
      if(t<D)l[t]=u[t]=x;
      v[t]=d;
      for(int j=1;j<=r;++j){x=at(p,t-3*j);d=x;d-=at(p,t-3*j-1);if(t<D){l[t]=min(l[t],x);u[t]=max(u[t],x);}v[t]=max(v[t],d);}
    }
    auto add_gauss=[&](P a,P& f){for(int j=1;j<=min(k,n-k);++j)a=mul_ratio(a,2*(n+1-j),2*j);assert(a.size()+k<=f.size());for(unsigned i=0;i<a.size();++i)f[i+k]+=a[i];};
    add_gauss(std::move(l),lo);add_gauss(std::move(u),hi);add_gauss(std::move(v),cu);
    if(k<n)p=mul_ratio(p,2*k+2,2*(n-k)-1);
  }
  int a=0,z=N-1;while(a<N&&!lo[a].neg())++a;while(z>=0&&!hi[z].pos())--z;
  for(int t=a+1;t<=z;++t)if(cu[t].pos())return false;
  return true;
}
bool unimodal(const P& p){bool seen=false;for(auto& x:p){if(x.neg())seen=true;if(seen&&x.pos())return false;}return true;}
P pairwise(const P& X,const P& Y,const P& D,int d){int N=X.size(); P p(N);for(int t=0;t<N;++t){Z v=Y[t];v+=at(X,t-3);v-=at(X,t-d);v-=at(Y,t-d-3);v-=at(D,t-3);if(t>=d+3)v+=D[t-d-3];if(t>=d)v+=p[t-d];p[t]=v;}return p;}
P sing(const P& J,const P& T,int d){int N=T.size(),h=2*d;P p(N);for(int t=0;t<N;++t){Z v=at(J,t-1);v-=at(J,t-h-1);v+=at(T,t-3);v-=at(T,t-4);v+=at(T,t-h-1);v-=at(T,t-h-3);if(t>=h+3)v+=p[t-h-3];p[t]=v;}return p;}
uint64_t fallback(int n,const P& p0){
  const int N=2*n*n+6;P T=mul_ratio(p0,2*n+1,1);T.resize(N);P J0(N);copy(T.begin(),T.end()-1,J0.begin()+1);
  vector<P> J(1,std::move(J0));for(int i=1;i<n;++i)J.push_back(sing(J.back(),T,i));
  auto guard=[&](const P& p,int i=-1,int j=-1,int k=-1){if(!unimodal(p)){cerr<<"FAIL "<<n<<" "<<i<<" "<<j<<" "<<k<<endl;exit(1);}};
  uint64_t ct=1;guard(T);for(int i=0;i<n;++i){guard(J[i],i);++ct;}
  for(int i=0;i<n;++i){vector<P> pair(n);
    for(int j=i+1;j<n;++j){pair[j]=pairwise(J[i],J[j],T,2*(j-i));guard(pair[j],i,j);++ct;}
    for(int j=i+1;j<n;++j)for(int k=j+1;k<n;++k){P p=pairwise(pair[j],pair[k],J[i],2*(k-j));guard(p,i,j,k);++ct;}
  }return ct;
}
#ifndef BG_ENVELOPE_ONLY
int main(int argc,char**argv){int first=argc>1?atoi(argv[1]):10,last=argc>2?atoi(argv[2]):49; assert(first>=1&&last<=49&&first<=last);
  bool exact=argc>3;
  for(int n=first;n<=last;++n){const P p0=init(n);
    if(!exact&&envelope(n,p0))cout<<n<<" envelope PASS"<<endl;
    else cout<<n<<" exact PASS "<<fallback(n,p0)<<endl;
  }
}

#endif
