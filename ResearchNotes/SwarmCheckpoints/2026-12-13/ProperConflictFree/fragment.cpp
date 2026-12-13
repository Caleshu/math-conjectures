// PCF5 fragment saturation. A boundary port reports (inside colour,outside colour).
// Each fragment has max degree 4 counting its ports, each internal vertex must see
// a singleton among neighbours including prescribed outside colours.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <map>
#include <memory>
#include <numeric>
#include <set>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
using V=vector<int>;
using Word=uint64_t;
using Rel=vector<Word>;
int width=4, mindeg=3;
long long steps=0;
int weight(const Rel& r){int n=0;for(auto x:r)n+=__builtin_popcountll(x);return n;}
bool test(const Rel&r,int i){return (r[i/64]>>(i%64))&1;}
void setbit(Rel&r,int i){r[i/64]|=Word(1)<<(i%64);}
bool subset(const Rel&r,const Rel&s){for(int i=0;i<r.size();i++)if(r[i]&~s[i])return false;return true;}
string name(const V&a){string z="";for(int x:a)z+=to_string(x);return z;}
struct Domain {
 V p; int m,k;
 vector<V> words, syms,perms;
 vector<int> index;
 // labels 0..m-1 inside vertices, m..m+k-1 external colours
 int id(const V&z)const{
  int lut[5]={-1,-1,-1,-1,-1},next=0,b=0;
  for(int x:z){if(lut[x]<0)lut[x]=next++;b=5*b+lut[x];}
  return index[b];
 }
 Domain(const V&part):p(part),m(p.size()),k(accumulate(p.begin(),p.end(),0)){
  int q=1;for(int i=0;i<k+m;i++)q*=5;
  index.assign(q,-1);
  V ends;for(int i=0;i<m;i++)for(int j=0;j<p[i];j++)ends.push_back(i);
  V z(m+k,0);
  function<void(int,int,int)> visit=[&](int l,int t,int b){
   if(l==m+k){index[b]=words.size();words.push_back(z);return;}
   for(int c=0;c<=min(4,t);c++){
    if(l>=m&&z[ends[l-m]]==c)continue;
    z[l]=c;visit(l+1,max(t,c+1),b*5+c);
   }
  };
  visit(0,0,0);
  V u(m);iota(u.begin(),u.end(),0);
  do {
   V a=u;bool ok=true;
   for(int i=0;i<m;i++){
    if(p[u[i]]!=p[i]){ok=false;break;}
    int pos=accumulate(p.begin(),p.begin()+u[i],m);
    for(int j=0;j<p[i];j++)a.push_back(pos+j);
   }
   if(!ok)continue;
   syms.push_back(u);V perm;
   for(const V&w:words){V v;for(int i:a)v.push_back(w[i]);perm.push_back(id(v));}
   perms.push_back(move(perm));
  }while(next_permutation(u.begin(),u.end()));
 }
 Rel zero()const{return Rel((words.size()+63)/64,0);}
 Rel change(const Rel&r,int i)const{
  Rel o=zero();const V&a=perms[i];
  for(int j=0;j<a.size();j++)if(test(r,a[j]))setbit(o,j);
  return o;
 }
};
map<V,unique_ptr<Domain>> domains;
Domain& domain(const V&p){
 if(!domains.count(p))domains[p]=make_unique<Domain>(p);
 return *domains[p];
}
struct Fragment{
 V p,ends;vector<pair<int,int>> edges;int n,id;
 Rel r; vector<Rel> orbit;
 bool live=true;
 void show()const{
  cout<<"#"<<id<<" n="<<n<<" state="<<name(p)<<" weight="<<weight(r)<<"/"<<domain(p).words.size()<<" endpoints";
  for(int i:ends)cout<<" "<<i;
  cout<<" edges";for(auto [i,j]:edges)cout<<" "<<i<<"-"<<j;
  cout<<endl;
 }
};
vector<unique_ptr<Fragment>> pool;
map<V,vector<Fragment*>> reps;
int cap=1500;
bool insert_frag(Fragment f){
 auto& group=reps[f.p];
 for(auto g:group)if(g->live)for(auto&r:g->orbit)if(subset(r,f.r))return false;
 if(weight(f.r)==0){
  cout<<"EMPTY RELATION"<<endl;f.show();exit(4);
 }
 for(auto g:group)if(g->live)for(auto&r:g->orbit)if(subset(f.r,r)){g->live=false;break;}
 Domain&d=domain(f.p);set<Rel> variants;
 for(int i=0;i<d.perms.size();i++)variants.insert(d.change(f.r,i));
 f.orbit.assign(variants.begin(),variants.end());
 f.id=pool.size();f.show();
 pool.push_back(make_unique<Fragment>(move(f)));group.push_back(pool.back().get());
 if(pool.size()>=cap){cout<<"POOL LIMIT"<<endl;exit(5);}
 return true;
}
void init(int k){
 Fragment f;f.p=V{ k };f.ends={0};f.n=1;
 Domain&d=domain(f.p);f.r=d.zero();
 for(int i=0;i<d.words.size();i++){
  const V&w=d.words[i];bool ok=false;
  for(int j=1;j<=k;j++)if(count(w.begin()+1,w.end(),w[j])==1)ok=true;
  if(ok)setbit(f.r,i);
 }
 insert_frag(move(f));
}
void join(const Fragment&a,const Fragment&b,const vector<pair<int,int>>&w){
 ++steps;
 auto&da=domain(a.p);auto&db=domain(b.p);
 int m=da.m+db.m;
 V residual=a.p;residual.insert(residual.end(),b.p.begin(),b.p.end());
 vector<V> link(m);
 Fragment f;f.n=a.n+b.n;f.edges=a.edges;
 for(auto [i,j]:b.edges)f.edges.emplace_back(a.n+i,a.n+j);
 for(auto [i,j]:w){
  f.edges.emplace_back(a.ends[i],a.n+b.ends[j]);
  j+=da.m;
  residual[i]--;residual[j]--;link[i].push_back(j);link[j].push_back(i);
 }
 V closed,order;
 for(int i=0;i<m;i++)(residual[i]?order:closed).push_back(i);
 stable_sort(order.begin(),order.end(),[&](int i,int j){return residual[i]>residual[j];});
 for(int i:order){f.p.push_back(residual[i]);f.ends.push_back(i<da.m?a.ends[i]:a.n+b.ends[i-da.m]);}
 auto&df=domain(f.p);f.r=df.zero();
 V col(m,-1),ca(da.m+da.k,-1),cb(db.m+db.k,-1);
 // No currently retained signature can subsume a partial output unless all its
 // true bits have already appeared in that output.
 auto&grp=reps[f.p];
 V start(m);int t=da.m;
 for(int i=0;i<m;i++){if(i==da.m)t=db.m;start[i]=t;t+=residual[i]+link[i].size();}
 const auto match=[&](auto&& self,int depth)->bool{
  if(depth==closed.size()){
   for(int i=0;i<m;i++){
    auto&v=i<da.m?ca:cb;v[i<da.m?i:i-da.m]=col[i];
    int pos=start[i];for(int j:link[i])v[pos++]=col[j];
   }
   return test(a.r,da.id(ca))&&test(b.r,db.id(cb));
  }
  int i=closed[depth];int forbid=0;for(int j:link[i])if(col[j]>=0)forbid|=1<<col[j];
  for(int c=0;c<5;c++)if(!(forbid>>c&1)){
   col[i]=c;
   if(self(self,depth+1)){col[i]=-1;return true;}
  }
  col[i]=-1;return false;
 };
 for(int g=0;g<df.words.size();g++){
  auto&z=df.words[g];int pos=df.m;
  for(int r=0;r<df.m;r++){
   int i=order[r];col[i]=z[r];auto&v=i<da.m?ca:cb;int j=start[i]+link[i].size();
   for(int h=0;h<residual[i];h++)v[j+h]=z[pos++];
  }
  bool good=true;
  for(auto [i,j]:w)if(col[i]>=0&&col[i]==col[da.m+j])good=false;
  if(good&&match(match,0))setbit(f.r,g);
 }
 if(f.p.empty()&&weight(f.r)>0)return;
 insert_frag(move(f));
}
void process(const Fragment&a,const Fragment&b){
 int k=domain(a.p).k+domain(b.p).k;V x=a.p,y=b.p;
 vector<pair<int,int>> w;
 auto rec=[&](auto&&self,int idx)->void{
  if(k-2*(int)w.size()<=width&&!w.empty())join(a,b,w);
  for(int j=idx;j<x.size()*y.size();j++){
   int l=j/y.size(),r=j%y.size();
   if(x[l]&&y[r]){
    x[l]--;y[r]--;w.emplace_back(l,r);self(self,j+1);w.pop_back();x[l]++;y[r]++;
   }
  }
 };
 rec(rec,0);
}
int main(int argc,char**argv){
 if(argc>1)width=atoi(argv[1]);
 if(argc>2)mindeg=atoi(argv[2]);
 assert(4<=width&&width<=5);
 for(int d=mindeg;d<=4;d++)init(d);
 for(int i=0;i<pool.size();i++)for(int j=0;j<=i;j++)if(pool[i]->live&&pool[j]->live)process(*pool[i],*pool[j]);
 cout<<"FIXED POINT after "<<steps<<" joins\n";
 for(auto&g:pool)if(g->live)g->show();
}
