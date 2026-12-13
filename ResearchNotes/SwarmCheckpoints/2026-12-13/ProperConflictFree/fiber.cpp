#include <iostream>
#include <vector>
#include <algorithm>
#include <numeric>
#include <cmath>
#include <string>
#include <random>
#include <utility>
#include <cstdint>
using namespace std;
int main(int argc,char **argv){
 int n,iterations=argc>1?atoi(argv[1]):6;string id;mt19937 gen(20261213);
 while(cin>>id>>n){
 vector<vector<int>>N(n),R;for(int i=0;i<2*n;i++){int a,b;cin>>a>>b;R.push_back({a,b});N[a].push_back(b);N[b].push_back(a);}
 for(auto&v:N){sort(v.begin(),v.end());if(find(R.begin(),R.end(),v)==R.end())R.push_back(v);}
 vector<int>p(n);p[0]=1;for(int i=1;i<n;i++)p[i]=5*p[i-1];int l=p.back();
 vector<vector<int>>go(4*n,vector<int>(l));
 for(int v=0;v<n;v++)for(int a=1;a<5;a++)for(int i=0;i<l;i++)go[4*v+a-1][i]=v==n-1?i:i+p[v]*(i/p[v]%5+a>=5?a-5:a);
 int best=1e9,best0=0;string us;
 for(int iter=0;iter<iterations;iter++){
 vector<int>D(l),E(l);D[0]=1;string w;
 for(int a=0;a<R.size();a++){
  const auto&r=R[a];int z=iter?1+gen()%(r.size()==2?2:4):1;w+=char('0'+z);
  fill(E.begin(),E.end(),0);
  for(int u:r){auto&G=go[4*u+z-1];for(int i=0;i<l;i++)E[i]+=D[G[i]];}
  for(int i=0;i<l;i++)if(E[i]>10000000)E[i]=10000000;
  swap(D,E);
 }
 int m=1e9,c=0;for(auto i:D)if(i){if(i<m){m=i;c=1;}else if(i==m)++c;}
 if(iter==0){cout<<id<<" uniform="<<m<<" x"<<c;}
 if(m<best||(m==best&&c>best0)){best=m;best0=c;us=w;}
 }
 cout<<" minimum="<<best<<" x"<<best0<<" w="<<us<<" rows="<<R.size()<<endl;
 }
}
