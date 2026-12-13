// C++17. Input: headerless graph6 with 2..10 vertices, connected.
// All certificates use exact integral calculations.
#include <algorithm>
#include <array>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using LL = long long;
using Mask = uint64_t;
constexpr int N=10;
using Pt=array<int,N+1>;
static int low(Mask m) {return __builtin_ctzll(m);}

static Mask bit(int i) { return Mask(1)<<i; }
static void require(bool cond) { if (!cond) throw runtime_error("internal check failed"); }

struct Graph {
    int n,m;
    string id;
    int nb[N]={};
    vector<pair<int,int>> edges;
    vector<Mask> comp;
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
        m=edges.size();comp.assign(m,0);
        for(int i=0;i<n;i++) {
            require(nb[i]!=0);
            for(int j=0;j<i;j++) if(nb[i]==nb[j]) twins=true;
        }
    }
    void compatibility() {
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
        if(tight==(1<<n)-1 && 2*accumulate(x.begin(),x.begin()+n,0)>5*x[N])V.push_back(x);
    }
    void vertices() {
        bool ruled[1<<N]={};
        for(int i=0;i<n;i++)for(int j=0;j<i;j++){
            int U=nb[i]|nb[j];
            if(ruled[U])continue;
            for(int X=U;X;X=(X-1)&U)ruled[X]=true;
        }
        for(int S=1; S<(1<<n);S++) {
            if(ruled[S])continue;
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

    }
};


LL separate=0;
bool odd_failed(const Graph &g,Mask S,const vector<vector<LL>> &tests) {
    // A chordless odd cycle of length >=5 projects injectively. Enumerate
    // the cycles by growing a chordless path from its least numbered vertex.
    vector<pair<Mask,Mask>> holes;
    for(Mask a=S;a;a&=a-1) {
        int r=low(a);
        auto path=[&](auto &&self,Mask p,Mask last,Mask avail,Mask close)->void {
            if(__builtin_popcountll(p)>=4 && !(__builtin_popcountll(p)&1)) {
                for(Mask z=close&g.comp[low(last)];z;z&=z-1) {
                    Mask c=p|bit(low(z));
                    Mask R=S&~c;
                    for(Mask w=c;w;w&=w-1)R&=~g.comp[low(w)];
                    holes.emplace_back(c,R);
                }
            }
            for(Mask z=avail&g.comp[low(last)];z;z&=z-1)
                self(self,p|bit(low(z)),bit(low(z)),avail&~g.comp[low(last)],close&~g.comp[low(last)]);
        };
        for(Mask z=a&g.comp[r];z;z&=z-1)
            path(path,bit(r)|bit(low(z)),bit(low(z)),a&~(g.comp[r]|bit(r)),a&g.comp[r]&~bit(low(z)));
    }
    int delta=0;
    for(int i=0;i<g.n;i++)delta=max(delta,__builtin_popcount(g.nb[i]));
    int t=__builtin_popcountll(S)/5;
    bool counted=false;
    for(auto [u,R]:holes)for(auto [v,Q]:holes)if(!(v&~R)){
        if(!counted){separate++;counted=true;}
        Mask H=R&Q;
        LL qmax=0;
        for(auto &c:tests) {
            LL z=0;
            for(Mask p=S;p;p&=p-1)z+=c[low(p)];
            for(Mask p=H;p;p&=p-1)z+=c[low(p)];
            LL den=c[g.m]/5;
            qmax=max(qmax,1000*z/den);
            if((10*den-z)*delta*delta<4*t*den)return true;
        }
        if(H||5*delta*delta<4*t){
          cerr<<g.id<<" common="<<__builtin_popcountll(H)<<" max="<<qmax<<" delta="<<delta<<" holes="<<u<<","<<v<<" H="<<H<<endl;
          return true;
        }
    }
    return false;
}
bool pack(const Graph&g,Mask S,const vector<LL>&c) {
    // On left/right copies of the compatibility graph with demands c, send
    // a bipartite flow. Each unit sent will save half a unit of cost.
    const int m=g.m,src=2*m,sink=2*m+1;
    LL a[92][92]={};
    LL sum=0;
    for(Mask s=S;s;s&=s-1){
        int x=low(s);
        a[src][x]=a[x+m][sink]=c[x];
        sum+=c[x];
        for(Mask t=S&g.comp[x];t;t&=t-1)a[x][low(t)+m]=c[x];
    }
    LL goal=2*(sum-c[m]);
    while(goal>0) {
        int q[92]={},par[92];
        fill(par,par+sink+1,-1);
        q[0]=src;
        par[src]=src;
        int sz=1;
        for(int h=0;h<sz && par[sink]<0;h++){
            int x=q[h];
            for(int y=0;y<=sink;y++)if(par[y]<0 && a[x][y]){
                par[y]=x;
                q[sz++]=y;
            }
        }
        if(par[sink]<0)return false;
        LL z=goal;
        for(int v=sink;v!=src;v=par[v])z=min(z,a[par[v]][v]);
        for(int v=sink;v!=src;v=par[v]){
            a[par[v]][v]-=z;
            a[v][par[v]]+=z;
        }
        goal-=z;
    }
    return true;
}


bool dominance(const Graph&g) {
    // A multiset of five open neighborhoods covering every vertex twice
    // implies sum x_i <= 5/2. No approximation.
    const int U=(1<<g.n)-1;
    int a[N],k=0;
    for(int i=0;i<g.n;i++){
        bool use=true;
        for(int j=0;j<g.n;j++)if(i!=j&&!(g.nb[i]&~g.nb[j])){use=false;break;}
        if(use)a[k++]=g.nb[i];
    }
    for(int i=0;i<k;i++)for(int j=0;j<i;j++)if((a[i]|a[j])==U)return true;
    for(int i=0;i<k;i++)for(int j=0;j<i;j++)for(int l=0;l<j;l++){
        int both=(a[i]&a[j])|((a[i]|a[j])&a[l]);
        int any=a[i]|a[j]|a[l];
        for(int x=0;x<k;x++)if((both|a[x])==U)return true;
        for(int x=0;x<l;x++)for(int y=0;y<x;y++)
            if((both|(any&(a[x]|a[y]))|(a[x]&a[y]))==U)return true;
    }
    return false;
}

bool cluster(const Graph&g,Mask S) {
    for(Mask x=S;x;x&=x-1){
        int a=low(x);
        auto D=g.comp[a]&S;
        for(Mask y=D;y;y&=y-1)if(D&~(g.comp[low(y)]|bit(low(y))))return false;
    }
    return true;
}

struct Stats {
    LL kept=0,cl=0,all=0,templates=0,points=0,pairs=0,cheap=0,lp=0,fail=0,diag=0;
    int maxpoints=0;

    void print() {
        cerr<<"inputs="<<all<<" distinct-neighborhood="<<templates<<" vertices="<<points
            <<" kept="<<kept<<" cl="<<cl<<" max_vertices="<<maxpoints<<" bilinear_tests="<<pairs<<" cheap="<<cheap
            <<" nontrivial="<<lp<<" unresolved="<<fail<<" paired="<<diag
            <<" separate="<<separate<<" cpu="<<double(clock())/CLOCKS_PER_SEC<<"s\n";
    }
} st;

void run(Graph &g) {
    st.all++;
    if(g.twins)return;
    st.templates++;
    if(dominance(g))return;
    st.kept++;
    g.vertices();st.points+=g.V.size();st.maxpoints=max(st.maxpoints,int(g.V.size()));
    vector<LL> c(g.m+1);
    vector<vector<LL>> tests;
    for(int i=0;i<(int)g.V.size();i++)for(int j=0;j<=i;j++) {
        st.pairs++;
        const Pt &x=g.V[i],&y=g.V[j];
        LL den=LL(x[N])*y[N],sum=0;
        for(int b=0;b<g.m;b++) {
            auto [u,v]=g.edges[b];
            c[b]=2*(LL(x[u])*y[v]+LL(y[u])*x[v]);
            sum+=c[b];
        }
        if(sum<=5*den){st.cheap++;continue;}
        c[g.m]=5*den;
        tests.push_back(c);
    }
    if(tests.empty())return;
    st.lp++;
    g.compatibility();
    Mask S=bit(g.m)-1;
    while(S) {
        Mask R=0;
        for(const auto &c:tests) {
            for(Mask t=S&~R;t;t&=t-1) {
                int e=low(t);
                LL tot=0;
                for(Mask p=S&~g.comp[e];p;p&=p-1)tot+=c[low(p)];
                if(tot>c[g.m]) R|=bit(e);
            }
        }
        if(S==R)break;
        S=R;
    }
    if(S){
        st.diag++;
        bool small=cluster(g,S);
        if(small)st.cl++;
        bool odd=!small && odd_failed(g,S,tests);
        int bad=0;
        for(auto &t:tests)if(!pack(g,S,t))bad++;
        if(odd||bad) {
            st.fail++;
            if(st.fail<=40)cout<<g.id<<" m="<<g.m<<" pairs="<<tests.size()<<" remaining="<<__builtin_popcountll(S)<<" odd="<<odd<<" bad="<<bad<<endl;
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
