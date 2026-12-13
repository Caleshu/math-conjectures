// Exact finite Bressoud--Goulden check for two exceptional vertices.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <unordered_map>
#include <vector>
using P=std::vector<__int128>;
using Table=std::unordered_map<uint64_t,P>;
int max_exp(int n){return n*(n-1)/2;}
__int128 get(const P& p,int j,int d){if(j<0||j>d)return 0;return p[std::min(j,d-j)];}
uint32_t del(uint32_t a,int i){uint32_t low=(1u<<i)-1;return (a&low)|((a>>1)&~low);}
uint64_t key(uint32_t x,uint32_t y){return (uint64_t(x)<<32)|y;}
std::vector<uint32_t> choices(int n){std::vector<uint32_t> r{0};for(int i=0;i<n;i++){r.push_back(1u<<i);for(int j=0;j<i;j++)r.push_back((1u<<i)|(1u<<j));}return r;}
struct Term {const P* child;int a,b,d;};
P eval(const std::vector<Term>& ts,int n){
  int d=max_exp(n);P p(d/2+1);__int128 current=0,mass=0,f=1;
  for(int i=2;i<=n;i++)f*=i;
  for(int j=0;j<=d/2;j++){
    __int128 slope=0;
    for(auto t:ts){
      slope+=get(*t.child,j-t.a,t.d);
      slope-=get(*t.child,j-t.b,t.d);
    }
    assert(slope>=0);
    current+=slope;assert(current<=f);
    p[j]=current;
    mass+=(2*j==d?1:2)*current;
  }
  assert(mass==f);
  return p;
}
int main(){
  P ord{1};Table one,two;int64_t total=0;
  for(int n=0;n<=24;n++){
    if(n){std::vector<Term> t{{&ord,0,n,max_exp(n-1)}};ord=eval(t,n);}
    auto opts=choices(n);Table s,r;
    for(auto x:opts){
      std::vector<Term> ts;
      for(int i=0;i<n;){bool a=(x>>i)&1;int len=1;
        if(!a)while(i+len<n&&!((x>>(i+len))&1))len++;
        ts.push_back({&one.at(del(x,i)),i+a,i+a+len,max_exp(n)});
        i+=len;
      }
      int a=n-__builtin_popcount(x);
      ts.push_back({&ord,a,a+1,max_exp(n)});
      s.emplace(x,eval(ts,n+1));
    }
    for(auto x:opts)for(auto y:opts){
      std::vector<Term> ts;
      for(int i=0;i<n;){int a=((x>>i)&1)+((y>>i)&1),len=1;
        if(!a)while(i+len<n&&!(((x|y)>>(i+len))&1))len++;
        ts.push_back({&two.at(key(del(x,i),del(y,i))),i+a,i+a+len,max_exp(n+1)});
        i+=len;
      }
      int a=n-__builtin_popcount(x),b=n-__builtin_popcount(y)+1;
      ts.push_back({&s.at(y),a,a+1,max_exp(n+1)});
      ts.push_back({&s.at(x),b,b+1,max_exp(n+1)});
      r.emplace(key(x,y),eval(ts,n+2));
    }
    total+=r.size(); one.swap(s);two.swap(r);
    std::cout<<n<<" "<<two.size()<<" PASS\n";
  }
  std::cout<<"total "<<total<<"\n";
}
