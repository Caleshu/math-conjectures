#include <iostream>
#include <vector>
#include <array>
#include <utility>
#include <numeric>
#include <map>
#include <set>
#include <algorithm>
#include <string>
#include <functional>
using namespace std;
using I=long long;
struct Mono {int pos, coef;};
int n,lim=40;
int X[20],A[20][4],d[20],out[20],from[20][2],to[20][2],ds[20];
pair<int,int>E[50];
vector<int>P;int used=0;
void pemake(int j,int z,int w){
 if(j==2*n){P[z]+=w;return;}
 auto [a,b]=E[j];pemake(j+1,z+X[a],w);pemake(j+1,z+X[b],-w);
}
struct Pair {int a,b,w;};
Pair Q[20][6];
I eval(int j,int z){
 if(j==n)return P[z];I ans=0;
 for(auto [a,b,w]:Q[j]){
   if(++ds[a]>4){--ds[a];continue;}
   if(++ds[b]<=4)ans+=w*eval(j+1,z+X[a]+X[b]);
   ds[a]--;ds[b]--;
 }
 return ans;
}
int parity(int i){
 int z=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++)z^=to[i][a]>from[i][b];
 return z;
}
set<vector<int>> seen;
map<I,int>vals;
void orientation(int j,int sign) {
 if(used==lim)return;
 if(j==2*n){
  int s=sign;vector<int>k;
  for(int i=0;i<n;i++){
   int a=to[i][0],b=to[i][1],c=from[i][0],e=from[i][1];
   if(min(a,b)>min(c,e)){swap(a,c);swap(b,e);s=-s;}
   k.push_back((1<<a)|(1<<b));Q[i][0]={a,a,1};Q[i][1]={b,b,1};Q[i][2]={a,b,-2};Q[i][3]={c,c,-1};Q[i][4]={e,e,-1};Q[i][5]={c,e,2};
  }
  if(seen.count(k))return;
  seen.insert(k);used++;
  I y=s*eval(0,0);vals[y]++;
  return;
 }
 auto [a,b]=E[j];for(int h=0;h<2;h++){
  if(out[a]<2&&d[b]<2){to[a][out[a]++]=b;from[b][d[b]++]=a;orientation(j+1,sign);out[a]--;d[b]--;}
  swap(a,b);sign=-sign;
 }
}
int main(int argc,char**argv){
 if(argc>1)lim=atoi(argv[1]);
 string id;while(cin>>id>>n){
  used=0;vals.clear();seen.clear();X[0]=1;for(int i=1;i<=n;i++)X[i]=X[i-1]*5;
  for(int i=0;i<2*n;i++) cin>>E[i].first>>E[i].second;
  P.assign(X[n],0);pemake(0,0,1);
  orientation(0,1);cout<<id<<" AT="<<P[(X[n]-1)/2]<<" ("<<used<<")";for(auto [z,c]:vals)cout<<" "<<z<<"x"<<c;cout<<endl;
 }
}
