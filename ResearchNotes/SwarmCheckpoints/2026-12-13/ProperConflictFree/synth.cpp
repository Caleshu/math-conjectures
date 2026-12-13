// Synthesis of a graph by adding a matching to a cubic base.
// Each valid coloring excludes all compatible completions at once. No graph census.
// Reads n and edges until EOF (0-based). Text output can be fed to the separate checker.
#include <cadical.hpp>
#include <algorithm>
#include <cassert>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using V=vector<int>;
using S=CaDiCaL::Solver;
int n,K=5,offset;
vector<V> H,options;
vector<pair<int,int>> choices;
mt19937 rng(749270);
int y(int i,int c){return offset+K*i+c+1;}
void proper(S& f,int i,int j,int guard=0){
 for(int c=0;c<K;c++){
  if(guard) f.clause(-guard,-y(i,c),-y(j,c));
  else f.clause(-y(i,c),-y(j,c));
 }
}
bool conflict(int i,int j,const V&c){
 auto&w=H[i];if(i==j)return c[w[0]]==c[w[1]]&&c[w[1]]==c[w[2]];
 return !( (1<<c[w[0]])^(1<<c[w[1]])^(1<<c[w[2]])^(1<<c[j]) );
}
bool allowed(int p,const V&c){
 auto [a,b]=choices[p];
 return (a==b||c[a]!=c[b])&&!conflict(a,b,c)&&!conflict(b,a,c);
}
bool valid(const V&pick,const V&c){
 for(int i=0;i<n;i++)for(int j:H[i])if(c[i]==c[j])return false;
 for(int p:pick)if(!allowed(p,c))return false;
 return true;
}
int quality(const V&pick,const V&c){
 if(!valid(pick,c))return -1;
 int score=0;for(int p=1;p<=offset;p++)if(allowed(p,c))++score;
 return score;
}
void improve(const V&pick,V&c) {
 V ix(n);iota(ix.begin(),ix.end(),0);
 int score=quality(pick,c);
 for(int k=0;k<3;k++) {
  shuffle(ix.begin(),ix.end(),rng);
  bool better=false;
  for(int v:ix){
   int a=c[v];
   for(int b=0;b<K;b++)if(b!=a){
    c[v]=b;int s=quality(pick,c);
    if(s>score){score=s;a=b;better=true;}
   }
   c[v]=a;
  }
  if(!better)break;
 }
}
void candidate(const V&pick){
 cout<<"candidate\n"<<n<<"\n";
 for(int i=0;i<n;i++)for(int j:H[i])if(i<j)cout<<i<<" "<<j<<"\n";
 for(int p:pick){auto [a,b]=choices[p];if(a!=b)cout<<a<<" "<<b<<"\n";}
}
int main(int argc,char**argv){
 int cap=argc>1?atoi(argv[1]):1000;
 if(argc>2)K=atoi(argv[2]);
 bool perfect=argc>3&&atoi(argv[3]);
 if(argc>4)rng.seed(atoi(argv[4]));
 assert(K>=3&&K<=5);
 if(!(cin>>n))return 99;assert(n<=160&&n>=4);
 H.resize(n);options.resize(n);
 int i,j;while(cin>>i>>j){
  assert(i>=0&&i<n&&j>=0&&j<n&&i!=j);
  assert(find(H[i].begin(),H[i].end(),j)==H[i].end());
  H[i].push_back(j);H[j].push_back(i);
 }
 for(auto&w:H)assert(w.size()==3);
 choices.push_back({-1,-1});
 V ix(n);iota(ix.begin(),ix.end(),0);shuffle(ix.begin(),ix.end(),rng);
 for(int a=0;a<n;a++)for(int b=a+(int)perfect;b<n;b++){
  int v=ix[a],u=ix[b];if(find(H[v].begin(),H[v].end(),u)!=H[v].end())continue;
  options[v].push_back(choices.size());if(u!=v)options[u].push_back(choices.size());
  choices.emplace_back(v,u);
 }
 offset=choices.size()-1;
 S synth,check;
 for(S*f:{&synth,&check}){
  f->set("quiet",1);f->set("seed",rng()%100000);f->set("elim",0);
  for(auto&W:options){
   f->clause(W);for(int a:W)for(int b:W)if(a<b)f->clause(-a,-b);
  }
  for(int p=1;p<=offset;p++)f->freeze(p);
 }
 for(int a=0;a<n;a++){
  V L;for(int c=0;c<K;c++){L.push_back(y(a,c));check.freeze(y(a,c));}
  check.clause(L);for(int b:L)for(int c:L)if(b<c)check.clause(-b,-c);
  for(int b:H[a])if(b>a)proper(check,a,b);
 }
 for(int p=1;p<=offset;p++){
  auto [a,b]=choices[p];if(a!=b)proper(check,a,b,p);
 }
 check.clause(y(0,0));check.clause(y(H[0][0],1));
 long long cov=0, refinements=0;
 for(int it=0;it<cap;it++){
  synth.limit("conflicts",50000);
  int status=synth.solve();
  if(status==20){cout<<"covered by "<<it<<" coloring clauses\n";return 0;}
  if(status==0){cout<<"learner budget after "<<it<<" coloring clauses\n";return 3;}
  V pick;for(int p=1;p<=offset;p++)if(synth.val(p)>0)pick.push_back(p);
  V c(n,-1);
  for(;;){
   for(int p:pick)check.assume(p);
   check.limit("conflicts",50000);
   int z=check.solve();
   if(z==0){cout<<"oracle limit\n";return 3;}
   if(z==20){candidate(pick);return 4;}
   for(int a=0;a<n;a++)for(int k=0;k<K;k++)if(check.val(y(a,k))>0)c[a]=k;
   bool ok=true;
   for(int p:pick){
    auto [a,b]=choices[p];
    auto refine=[&](int u,int v){
     if(!conflict(u,v,c))return;
     V clause{-p};for(int w:H[u])clause.push_back(-y(w,c[w]));
     if(u!=v)clause.push_back(-y(v,c[v]));
     check.clause(clause);ok=false;refinements++;
    };
    refine(a,b);if(a!=b)refine(b,a);
   }
   if(ok)break;
  }
  improve(pick,c);
  assert(valid(pick,c));
  V cover;for(int p=1;p<=offset;p++)if(!allowed(p,c))cover.push_back(p);
  cov+=offset-cover.size();synth.clause(cover);
 }
 cout<<"budget "<<cap<<" coloring clauses, mean compatible fraction "<<1.0*cov/(cap*offset)<<" lazy constraints "<<refinements<<endl;
 return 3;
}
