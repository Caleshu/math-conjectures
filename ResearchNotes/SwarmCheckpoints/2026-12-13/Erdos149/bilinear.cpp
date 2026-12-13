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
constexpr int N=10;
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
        require(2<=n && n<=N && s.size()==1+(n*(n-1)/2+5)/6);
        int h=0;
        for(int j=1;j<n;j++) for(int i=0;i<j;i++,h++)
            if((s[1+h/6]-63)>>(5-h%6)&1) {
                nb[i]|=1<<j;nb[j]|=1<<i;
                edges.emplace_back(i,j);
            }
        m=edges.size();comp.assign(m,0);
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
    void solve_ps(int k,const int *ix,const int *rr) {
        LL A[N][N+1];
        for(int i=0;i<k;i++) {
            for(int j=0;j<k;j++) A[i][j]=(rr[i]>>ix[j])&1;
            A[i][k]=1;
        }
        LL d=1;
        for(int j=0;j<k;j++) {
            int p=j;
            while(p<k && A[p][j]==0)p++;
            if(p==k)return;
            if(p!=j)for(int b=0;b<=k;b++)swap(A[p][b],A[j][b]);
            LL t=A[j][j];
            for(int a=0;a<k;a++)if(a!=j){
                for(int b=0;b<=k;b++)if(b!=j) {
                    LL value=t*A[a][b]-A[a][j]*A[j][b];
                    require(value%d==0);
                    A[a][b]=value/d;
                }
                A[a][j]=0;
            }
            d=t;
        }
        Pt x={};
        int g=abs((int)d);
        for(int i=0;i<k;i++) {
            require(A[i][i]==d);
            if(A[i][k]*d<=0 || abs(A[i][k])>abs(d))return;
            x[ix[i]]=abs((int)A[i][k]);
            g=gcd(g,x[ix[i]]);
        }
        x[N]=abs((int)d);
        for(int &z:x)z/=g;
        int tight=0;
        for(int i=0;i<n;i++) {
            int val=0;
            for(int z=nb[i];z;z&=z-1)val+=x[low(z)];
            if(val>x[N])return;
            if(val==x[N])tight|=nb[i];
        }
        // Discard nonmaximal vertices: increasing an uncovered coordinate
        // preserves all tight rows, so the objective cannot require it.
        if(tight==(1<<n)-1)V.push_back(x);
    }
    void vertices() {
        for(int S=1; S<(1<<n);S++) {
            int ix[N],rows[N],k=0,c=0;
            for(int w=S;w;w&=w-1)ix[k++]=low(w);
            for(int i=0;i<n;i++) {
                const int r=nb[i]&S;
                if(!r)continue;
                bool use=true;
                for(int j=0;j<n;j++) {
                    const int q=nb[j]&S;
                    // A strict subrow cannot be tight on a positive support.
                    if(!(r&~q) && (r!=q || j<i)) {use=false;break;}
                }
                if(use)rows[c++]=r;
            }
            if(c<k)continue;
            int z[N],picked[N];
            for(int j=0;j<k;j++)z[j]=j;
            for(;;) {
                for(int j=0;j<k;j++)picked[j]=rows[z[j]];
                solve_ps(k,ix,picked);
                int j=k-1;
                while(j>=0 && z[j]==c-k+j)j--;
                if(j<0)break;
                z[j]++;
                while(++j<k)z[j]=z[j-1]+1;
            }
        }
        sort(V.begin(),V.end());V.erase(unique(V.begin(),V.end()),V.end());
        require(!V.empty());
    }
};

struct LP {
    int n,m;
    vector<vector<double>> D;
    vector<int> basic,non;
    vector<double> y,lambda;
    LP(const Graph &g):n(g.m),m(g.col.size()),D(m+1,vector<double>(n+1)),
        basic(m),non(n),y(m),lambda(n){}
    bool solve(const Graph &g,const vector<LL>& c) {
        // Maximize c.lambda subject to induced matching sums <= 1.
        for(int i=0;i<m;i++) {
            basic[i]=n+i;
            for(int j=0;j<n;j++)D[i][j]=double((g.col[i]>>j)&1);
            D[i][n]=1;
        }
        for(int j=0;j<n;j++)non[j]=j,D[m][j]=-double(c[j]);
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

struct Stats {
    LL all=0,templates=0,points=0,pairs=0,cheap=0,lp=0,fail=0,diag=0;
    int maxpoints=0;
    double bestGapValue=0;
    string gapId="";
    void print() {
        cerr<<"inputs="<<all<<" distinct-neighborhood="<<templates<<" vertices="<<points
            <<" max_vertices="<<maxpoints<<" bilinear_tests="<<pairs<<" cheap="<<cheap
            <<" LP="<<lp<<" unresolved="<<fail<<" on_diagonal="<<diag
            <<" cpu="<<double(clock())/CLOCKS_PER_SEC<<"s\n";
    }
} st;

LL check_cover(const Graph&g,const vector<LL>&c,const vector<double>&y,int scale) {
    vector<LL> cover(g.m,0);
    LL total=0;
    for(int a=0;a<(int)y.size();a++)if(y[a]>0) {
        if(!isfinite(y[a]) || y[a]>1e8)return (1LL<<59);
        const LL q=llround(scale*y[a]);
        if(!q)continue;
        total+=q;
        // Independent check of every used set by the endpoint definition.
        int banned=0;
        for(Mask s=g.col[a];s;s&=s-1) {
            int j=low(s);
            auto [x,z]=g.edges[j];
            require(!(banned&((1<<x)|(1<<z))));
            banned|=g.nb[x]|g.nb[z];
            cover[j]+=q;
        }
    }
    // Add any missing singleton coverage exactly.
    for(int j=0;j<g.m;j++)total+=max(0LL,scale*c[j]-cover[j]);
    return total;
}

void run(Graph &g) {
    st.all++;
    if(g.twins)return;
    st.templates++;
    g.vertices();st.points+=g.V.size();st.maxpoints=max(st.maxpoints,int(g.V.size()));
    g.matchings(bit(g.m)-1);
    LP lp(g);
    vector<LL> c(g.m);
    for(int i=0;i<(int)g.V.size();i++)for(int j=0;j<=i;j++) {
        st.pairs++;
        const Pt &x=g.V[i],&y=g.V[j];
        LL den=LL(x[N])*y[N],sum=0;
        for(int b=0;b<g.m;b++) {
            auto [u,v]=g.edges[b];
            c[b]=LL(x[u])*y[v]+LL(y[u])*x[v];
            sum+=c[b];
        }
        if(2*sum<=5*den){st.cheap++;continue;}
        st.lp++;
        bool ok=false;
        if(lp.solve(g,c)) {
            for(int s:{1,2,3,4,5,6,7,8,12,24,60,120,840,5040,1000000})
                if(2*check_cover(g,c,lp.y,s)<=5*den*s){ok=true;break;}
        }
        if(!ok) {
            st.fail++;
            if(i==j)st.diag++;
            if(st.fail<=8 || i==j) {
                cout<<g.id<<"  X";
                for(int u=0;u<g.n;u++)cout<<" "<<x[u];
                cout<<" /"<<x[N]<<"  Y";
                for(int u=0;u<g.n;u++)cout<<" "<<y[u];
                cout<<" /"<<y[N]<<"  trial="<<lp.D[lp.m][lp.n]/(2*den)<<"  price";
                for(double a:lp.lambda)cout<<" "<<a;
                cout<<endl;
            }
        }
    }
}
int main() {
    string line;
    while(cin>>line) {
        Graph g(line); run(g);
        if(st.all%1000000==0)st.print();
    }
    st.print();return st.fail?1:0;
}
