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



#include <random>
struct Candidate{
 int n;
 vector<int> row;
 vector<double>w;
 double z;
 string id;
 Candidate(int _n):n(_n),row(n),w(n,1.),z(0){}
 void edge(int x,int y){
  if(x==y)return;
  row[x]^=1<<y;row[y]^=1<<x;
 }
 string code()const{
  string t(1+(n*(n-1)/2+5)/6,63);
  t[0]+=n;
  for(int j=1,h=0;j<n;j++)for(int i=0;i<j;i++,h++)
   if(row[i]>>j&1)t[1+h/6]+=1<<(5-h%6);
  return t;
 }
 bool print(){
  cout<<"score="<<z<<" graph6="<<code()<<" w=";
  for(auto x:w)cout<<x<<",";
  cout<<endl;return z>1.0000001;
 }
};
int mode=0;
double evaluate(Candidate &a){
 int cnt=0;
 for(int r:a.row){if(!r)return 0;cnt+=pc(r);}
 if(cnt>=128)return 0;
 Graph g(a.code());int n=g.n,m=g.m;
 LP lp(g);vector<double>d(n);double D=0;
 auto sum=[&](int s){double b=0;for(;s;s&=s-1)b+=a.w[low(s)];return b;};
 for(int x=0;x<n;x++)D=max(D,d[x]=sum(a.row[x]));
 auto scale=[&](double x,double y)->double {
  if(mode==0||mode==1)return 5./16*(x+y)*(x+y);
  if(mode==2)return .625*D*(x+y);
  if(mode==3)return 1.25*max(x,y)*max(x,y);
  if(mode==4)return .625*(x*x+y*y);
  if(mode==5)return .625*(x*x+y*y)+.375*abs(x*x-y*y);
  return .625*(x*x+y*y)+.625*abs(x*x-y*y);
 };
 for(int i=0;i<m;i++){
   auto [x,y]=g.edges[i];int B=g.nb[x]|g.nb[y];
   lp.D[i][i]=scale(d[x],d[y])/(a.w[x]*a.w[y]);
   for(Mask z=g.comp[i];z;z&=z-1){
     int j=low(z);auto [u,v]=g.edges[j];
     double a=d[u],b=d[v], c=sum(g.nb[u]&~B),dd=sum(g.nb[v]&~B);
     lp.D[i][j]=mode==1?(1.+2.*(a+b-c-dd)/(a+b)):scale(a,b)/scale(c,dd);
   }
 }
 if(!lp.solve())return 0;
 return lp.D[m][m];
}
int main(int argc,char**argv){
 if(argc<5)return 1;
 mode=atoi(argv[1]);int n=atoi(argv[2]),rounds=atoi(argv[3]),steps=atoi(argv[4]);
 require(5<=n&&n<=20);
 mt19937_64 rng(149+mode+37*n);
 auto unit=[&](){return generate_canonical<double,53>(rng);};
 auto pick=[&](){return rng()%n;};
 Candidate best(n);double top=0;LL cnt=0;
 for(int run=0;run<rounds;run++){
  Candidate a(n);
  for(int i=0;i<n;i++)a.edge(i,(i+1)%n);
  if(run%3==1){
   fill(a.row.begin(),a.row.end(),0);
   for(int i=0;i<n;i++)for(int j=0;j<i;j++)
       if(abs(i%5-j%5)==1||abs(i%5-j%5)==4)a.edge(i,j);
  } else if(run%3==2){
   for(int i=0;i<n;i++)for(int j=0;j<i;j++)if(unit()<.25)a.edge(i,j);
  }
  for(double &z:a.w)z=run%2?1.:exp(3*unit()-1.5);
  a.z=evaluate(a);
  for(int step=0;step<steps;step++){
   Candidate b=a;
   int u=pick(),v=pick();
   double temp=.025*pow(.0005,step/double(steps));
   if(unit()<.62) {
     double factor=exp((2*unit()-1)*(.01+2.5*pow(temp/.025,.4)));
     b.w[u]=max(.05,min(20.,b.w[u]*factor));
   }else if(unit()<.8) b.edge(u,v);
   else {b.edge(u,v);b.edge(u,pick());}
   b.z=evaluate(b);cnt++;
   if(b.z>top) {top=b.z;best=b;if(top>1.0000001&&best.print())return 2;}
   if(b.z>0&&(b.z>=a.z||unit()<exp((b.z-a.z)/temp)))a=b;
  }
 }
 cout<<"mode="<<mode<<" trials="<<cnt<<" cpu="<<double(clock())/CLOCKS_PER_SEC<<" ";
 best.print();
}
