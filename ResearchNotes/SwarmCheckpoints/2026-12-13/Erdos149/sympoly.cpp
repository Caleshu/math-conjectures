// C++17. Input: headerless graph6 with 2..10 vertices, connected.
// All acceptances use exact integral checks. Floating point is used only
// to propose covers, not to certify a bound or compute polytope vertices.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using LL = long long;
using Mask = uint64_t;
constexpr int N=24;
using Pt=array<int,N+1>;
static int low(Mask m) {return __builtin_ctzll(m);}
static int pc(Mask m) {return __builtin_popcountll(m);}
static Mask bit(int i) { return Mask(1)<<i; }
static void require(bool cond) { if (!cond) throw runtime_error("internal check failed"); }

struct Graph {
    int n,m;
    string id;
    int nb[N]={};
    vector<pair<int,int>> edges;
    vector<Mask> comp, col;
    vector<Pt> V;
    bool twins=false;
    Graph(string s):id(s) {
        n=s[0]-63;
        require(2<=n && n<=N && int(s.size())==1+(n*(n-1)/2+5)/6);
        int h=0;
        for(int j=1;j<n;j++) for(int i=0;i<j;i++,h++)
            if((s[1+h/6]-63)>>(5-h%6)&1) {
                nb[i]|=1<<j;nb[j]|=1<<i;
                edges.emplace_back(i,j);
            }
        m=edges.size();require(m<64);comp.assign(m,0);
        for(int i=0;i<n;i++) {
            require(nb[i]!=0);
            for(int j=0;j<i;j++) if(nb[i]==nb[j]) twins=true;
        }
        for(int i=0;i<m;i++) {
            auto [a,b]=edges[i];
            for(int j=0;j<i;j++) {
                auto [c,d]=edges[j];
                if(((nb[a]|nb[b])&((1<<c)|(1<<d)))==0) {
                    comp[i]|=bit(j);comp[j]|=bit(i);
                }
            }
        }
    }
    void matchings(Mask possible,Mask old=0,Mask q=0) {
        if(!possible) { if(!old) col.push_back(q); return; }
        int pivot=low(possible|old);
        for(Mask f=possible&~comp[pivot]; f; f&=f-1) {
            int j=low(f);
            matchings(possible&comp[j],old&comp[j],q|bit(j));
            possible^=bit(j);old|=bit(j);
        }
    }
};
struct LP {
    int n,m;
    vector<vector<double>> D;
    vector<int> basic,non;
    vector<double> y,lambda;
    LP(const Graph &g):n(g.m),m(g.m),D(m+1,vector<double>(n+1)),
        basic(m),non(n),y(m),lambda(n){}
    bool solve() {
        // Maximize c.lambda subject to induced matching sums <= 1.
        for(int i=0;i<m;i++) {
            basic[i]=n+i;

            D[i][n]=1;
        }
        for(int j=0;j<n;j++)non[j]=j,D[m][j]=-1.;
        D[m][n]=0;
        for(int steps=0;steps<5000;steps++) {
            int j=-1;
            for(int b=0;b<n;b++)if(D[m][b]<-1e-8 && (j<0 || non[b]<non[j]))j=b;
            if(j<0) {
                fill(y.begin(),y.end(),0.);
                fill(lambda.begin(),lambda.end(),0.);
                for(int a=0;a<m;a++)if(basic[a]<n)lambda[basic[a]]=D[a][n];
                for(int b=0;b<n;b++)if(non[b]>=n)y[non[b]-n]=D[m][b];
                return true;
            }
            int i=-1;double best=0;
            for(int a=0;a<m;a++)if(D[a][j]>1e-10) {
                double t=D[a][n]/D[a][j];
                if(i<0 || t<best-1e-10 || (abs(t-best)<=1e-10 && basic[a]<basic[i])) {
                    best=t;i=a;
                }
            }
            if(i<0)return false;
            const double p=D[i][j];
            for(int a=0;a<=m;a++)if(a!=i && D[a][j]!=0) {
                double coef=D[a][j]/p;
                for(int b=0;b<=n;b++)D[a][b]-=coef*D[i][b];
                D[a][j]=-coef;
            }
            for(int b=0;b<=n;b++)D[i][b]/=p;
            D[i][j]=1./p;
            swap(basic[i],non[j]);
        }
        return false;
    }
};


int main(int argc,char** argv){
 int mode=argc>1?atoi(argv[1]):0;
 string line; LL count=0,fail=0;
 double high=0; string record;
 while(cin>>line){
  Graph g(line);count++;
  int m=g.m,n=g.n;
  LP lp(g);
  vector<int> deg(n);
  int Delta=0;
  for(int j=0;j<n;j++)Delta=max(Delta,deg[j]=pc(g.nb[j]));
  double h=mode*0.05;
  auto weight=[&](int x,int y)->double {
     double a=1.-x/double(Delta),b=1.-y/double(Delta);
     return 1.+(a+b)+h*(a*a+b*b);
  };
  for(int i=0;i<m;i++){
    auto [x,y]=g.edges[i];int B=g.nb[x]|g.nb[y];
    lp.D[i][i]=1.25*Delta*Delta/weight(deg[x],deg[y]);
    for(Mask z=g.comp[i];z;z&=z-1){
      int j=low(z);auto [u,v]=g.edges[j];
      int a=deg[u],b=deg[v], c=pc(g.nb[u]&~B),d=pc(g.nb[v]&~B);
      lp.D[i][j]=weight(c,d)/weight(a,b);
    }
  }
  vector<double> v(m,1./m),w(m);
  vector<vector<double>> A(m,vector<double>(m));
  for(int i=0;i<m;i++)for(int j=0;j<m;j++){
     auto [x,y]=g.edges[i];auto [u,v]=g.edges[j];
     A[i][j]=((1-lp.D[i][j])*weight(deg[u],deg[v])+(1-lp.D[j][i])*weight(deg[x],deg[y]))*.5;
  }
  double opt=0;
  for(int steps=0;steps<40;steps++){
    double q=0;
    for(int i=0;i<m;i++) {
     double t=0;for(int j=0;j<m;j++)if(j!=i)t+=A[i][j]*v[j];
     v[i]=max(0.,t/(-A[i][i]));
     q+=v[i];
    }
    if(!q){opt=0;break;}
    for(double &x:v)x/=q;
    if(steps>=5&&(q<.9999||q>1.0001||steps==39)){
       double b=0,c=0;
       for(int i=0;i<m;i++){
         c+=v[i]*v[i];
         for(int j=0;j<m;j++)b+=A[i][j]*v[i]*v[j];
       }
       opt=1+b/c/(1.25*Delta*Delta);
       if(opt>1.00001||q<.9999)break;
    }
  }
  if(opt>1.000001){
    if(fail++<6)cout<<"failure "<<line<<" value="<<opt<<endl;
  }
  if(opt>high){high=opt;record=line;}
 }
 cout<<"mode="<<mode<<" graphs="<<count<<" fails="<<fail<<" max="<<high<<" at "<<record<<" cpu="<<double(clock())/CLOCKS_PER_SEC<<endl;
}
