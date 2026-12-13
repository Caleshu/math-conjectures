// All-distinct tournaments up to size 12. See FiniteScores.md.
// Compile with C++17 and -ftrapv.
#ifdef NDEBUG
#error "Keep all assertions enabled"
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
using Int=int64_t;
using Key=uint64_t;
using Tour=array<int,16>;
int pc(int a){return __builtin_popcount((unsigned)a);}
int D(int n){return n*(n-1)/2;}
constexpr int MAXD=110;
constexpr Int INF=Int(1)<<57;
Key key(const int *a,int n){
    Key z=0;
    for(int i=0;i<n;i++)z=(z<<4)|a[i];
    return z;
}
void printKey(Key z,int n) {
   for(int j=n-1;j>=0;j--)cerr<<int(z>>(4*j)&15)<<" ";
}

struct Query{int r=0;int root=0;int l=0;int b[12]{};};
int start=9,finish=12;
using Prices=array<array<Int,16>,16>;
vector<Query> q[17];

int offset[17][17]{};
void setQueries(){
    for(int n=finish;n>=start;n--){
        if(n>start)for(int r=1+D(n)%2;r<n-1;r+=2){
            Query y;y.r=r;y.root=n;
            q[n].push_back(y);
        }
        if(n==start)break;
        for(int d=(n-1)%2;d<n;d+=2){
            offset[n][d]=q[n-1].size();
            for(auto y:q[n]){y.b[y.l++]=d;q[n-1].push_back(y);}
        }
    }
}
struct State{
    vector<Int> lo;
    void fillinf(){lo.assign(q[start].size(),INF);}
    void exact(const Int*f,int n){
        int v=D(n);for(int i=1;i<=v/2;i++)assert(f[i]>=f[i-1]);
        if(n!=start)return;
        Int a[MAXD*2+8]{};
        auto get=[&](int k)->Int{return k<0||k>v?0:f[k];};
        for(int r=1+D(n)%2;r<=D(n)+1;r+=2){
            int k=(v+1-r)/2;a[MAXD+r]=get(k)-get(k-1);a[MAXD-r]=-a[MAXD+r];
        }
        for(size_t j=0;j<q[n].size();j++){
            const auto&p=q[n][j];Int c=0;
            for(int mask=0;mask<(1<<p.l);mask++){
                int r=p.r;
                for(int i=0;i<p.l;++i)r+=(mask>>i&1)?p.b[i]:-p.b[i];
                c+=a[MAXD+r];
            }
            lo[j]=min(lo[j],c);
        }
    }
    int check(int n,int maxd){
        int bad=0;
        for(size_t j=0;j<q[n].size();j++){
            const auto&p=q[n][j];if(p.root!=n)continue;
            if(p.r<maxd&&lo[j]<0)++bad;
        }
        return bad;
    }
};
using Map=unordered_map<Key,State>;
Key canonical(const Tour&T,int n){
    // Sort by degree and multiset of out-neighbor degrees. Minimize over ties.
    int a[16]{},d[16]{};
    Key sig[16]{};
    for(int i=0;i<n;i++)a[i]=i,d[i]=pc(T[i]);
    for(int i=0;i<n;i++){
        sig[i]=(Key)d[i]<<56;
        for(int s=T[i];s;s&=s-1)sig[i]+=Key(1)<<(4*d[__builtin_ctz(s)]);
    }
    sort(a,a+n,[&](int i,int j){return sig[i]!=sig[j]?sig[i]<sig[j]:i<j;});
    int ends[17]{};
    for(int i=0;i<n;){
        int j=i+1;while(j<n&&sig[a[j]]==sig[a[i]])j++;
        ends[i]=j;i=j;
    }
    Key best=~Key(0);
    auto walk=[&](auto&&self,int i)->void{
        if(i<n){int j=ends[i]; do{self(self,j);}while(next_permutation(a+i,a+j));return;}
        Key z=0;
        for(int j=1;j<n;j++)for(int k=0;k<j;k++)z=2*z+((T[a[k]]>>a[j])&1);
        best=min(best,z);
    };
    walk(walk,0);return best;
}
template<typename Callback>
void extensions(const vector<Tour>&base,int n,bool dedup,Callback f) {
    unordered_set<Key> seen;
    int m=1<<(n-1);
    for(const auto&B:base)for(int win=0;win<m;win++){
        int d=pc(win); if(2*d>n-1)continue;
        Tour T=B;
        T[n-1]=win;
        bool ok=true;
        for(int i=0;i<n-1;i++){
            if(!(win>>i&1))T[i]|=m;
            if(pc(T[i])<d){ok=false;break;}
        }
        if(ok&&(!dedup||seen.insert(canonical(T,n)).second))f(T);
    }
}
void exactSingle(Map &out,const Tour &T,int n){
    int d[16];
    for(int i=0;i<n;i++)d[i]=pc(T[i]);
    sort(d,d+n);
    auto r=out.try_emplace(key(d,n));
    State& v=r.first->second;
    if(r.second)v.fillinf();
    static Int a[1<<10][50];
    a[0][0]=1;
    assert(n<=10);
    for(int s=1;s<(1<<n);s++){
        int l=pc(s),len=D(l-1)+1;
        fill(a[s],a[s]+D(l)+1,0);
        for(int b=s;b;b&=b-1){
            int i=__builtin_ctz(b),j=s^(1<<i),p=pc(s&T[i]);
            for(int k=0;k<len;k++)a[s][p+k]+=a[j][k];
        }
    }
    v.exact(a[(1<<n)-1],n);
}
long long nopts=0;
State boundSingle(int n,const int* d,const Map& prev){
    struct Elem {int g;const Int*v;array<int,16> w;Int price;};
    vector<Elem> opts[16];
    int deg[16]{},counts[16]{},length=0,totalg=0;
    for(int j=0;j<n;j++)totalg+=(2*d[j]+1-n)*(2*d[j]+1-n);
    totalg=(n-3)*totalg+n*(n-1);
    State out; int size=q[n].size();
    out.lo.assign(size,0); vector<Int> row(size);
    for(int lead=0;lead<n;){
        int p=d[lead],m=1;
        while(lead+m<n&&d[lead+m]==p)m++;
        int i=0,c[16]{},w[16]{},e[16]{};
        for(int j=0;j<n;){
            int k=j+1;while(k<n&&d[k]==d[j])k++;
            c[i]=k-j-(lead==j); w[i]=d[j];
            if(c[i])++i;
            j=k;
        }
        int t=i;array<int,16> won{};deg[length]=p;
        fill(row.begin(),row.end(),INF);int off=offset[n][abs(2*p-n+1)];
        auto visit=[&](auto&&self,int q,int k,int need)->void{
            if(q<t){
                int v=w[q],nxt=k+c[q];
                for(int x=max({0,need-(n-1-nxt),v==0?c[q]:0});x<=min(need,(v==n-1?0:c[q]));x++){
                    for(int j=k;j<nxt;j++)e[j]=v-(j<nxt-x);
                    won[v]=x;self(self,q+1,nxt,need-x);
                }
                return;
            }
            assert(k==n-1&&!need);
            auto u=prev.find(key(e,n-1));if(u==prev.end())return;
            nopts++;
            const auto& v=u->second;
            int g=0;
            for(int j=0;j<n-1;j++)g+=(2*e[j]+2-n)*(2*e[j]+2-n);
            opts[length].push_back({g,&v.lo[off],won,0});
            for(int k=0;k<size;k++)row[k]=min(row[k],v.lo[k+off]);
        };
        visit(visit,0,0,p);
        assert(row[0]!=INF);
        for(int k=0;k<size;k++)out.lo[k]+=row[k]*m;
        counts[length++]=m;
        lead+=m;
    }
    for(int k=0;k<size;k++){
        if(q[n][k].root==n&&out.lo[k]>=0)continue;
        Int best=out.lo[k]*1024,bestbeta=0;
        auto get=[&](Int beta)->pair<Int,int>{
            Int s=-beta*totalg; int g=-totalg;
            for(int j=0;j<length;j++){
                Int a=INF;int w=0;
                for(auto& e:opts[j]){
                    Int x=1024*e.v[k]+beta*e.g;
                    if(x<a)a=x,w=e.g;
                }
                s+=a*counts[j];g+=w*counts[j];
            }
            if(s>best){best=s;bestbeta=beta;}return {s,g};
        };
        auto a=get(0);
        if(a.second){
            Int sign=a.second>0?1:-1;
            Int beta=sign*max<Int>(16,abs(out.lo[k])/100);
            auto b=get(beta);
            while(sign*b.second>0){beta*=8;b=get(beta);}
            Int u=0,v=beta;
            for(int j=0;j<10;j++){
                if(b.second==0||a.second==b.second)break;
                Int c=(b.first-a.first+a.second*u-b.second*v)/(a.second-b.second);
                if(c==u||c==v)break;
                auto w=get(c);
                if(w.second==0)break;
                if(w.second*sign>0)u=c,a=w;else v=c,b=w;
            }
        }

        Prices prices{};
        // Dual operation on the number of directed arcs between two groups.
        // From optional energy warm start, the exact compensated sum of row minima.
        for(int i=0;i<length;i++)for(auto&e:opts[i])e.price=1024*e.v[k]+bestbeta*e.g;
        for(int iter=0;iter<2;iter++)for(int i=0;i<length;i++)for(int j=i;j<length;j++){
            const int s=counts[i],t=i==j?0:counts[j];
            if(s==1&&!t)continue;
            int iv=deg[i],jv=deg[j];
            Int a[16],b[16];for(int x=0;x<=counts[j];x++)a[x]=INF;
            for(int x=0;x<=s;x++)b[x]=INF;
            for(auto&e:opts[i])a[e.w[jv]]=min(a[e.w[jv]],e.price);
            if(t)for(auto&e:opts[j])b[e.w[iv]]=min(b[e.w[iv]],e.price);
            int W=t?s*t:D(s);
            auto eval=[&](Int beta){
                int g=-W;Int val=-beta*W;
                Int lo=INF;int z=0;
                for(int x=0;x<=counts[j];x++)if(a[x]<INF&&a[x]+beta*x<lo)lo=a[x]+beta*x,z=x;
                val+=s*lo;g+=s*z;
                if(t){
                    lo=INF;z=0;
                    for(int x=0;x<=s;x++)if(b[x]<INF&&b[x]+beta*x<lo)lo=b[x]+beta*x,z=x;
                    val+=t*lo;g+=t*z;
                }
                return pair<Int,int>(val,g);
            };
            Int baseprice=eval(0).first,peak=baseprice,cost=0;
            auto check=[&](Int*pr,int len){
                for(int x=0;x<len;x++)if(pr[x]!=INF)for(int y=x+1;y<=len;y++)if(pr[y]!=INF){
                    Int z=(pr[x]-pr[y])/(y-x);
                    Int cur=eval(z).first;
                    if(cur>peak)peak=cur,cost=z;
                }
            };
            check(a,counts[j]);if(t)check(b,s);
            if(cost){
                prices[i][j]+=cost;
                for(auto&e:opts[i])e.price+=cost*e.w[jv];
                if(t)for(auto&e:opts[j])e.price+=cost*e.w[iv];
                best+=peak-baseprice;
            }
        }

        Prices bestcost=prices;
        if(q[n][k].r<=2){
            // A simultaneous dual improvement. Every evaluated lower bound is integral.
            Int step=1;
            for(int i=0;i<length;i++){
                Int a=INF,b=-INF;
                for(auto&e:opts[i]){a=min(a,e.price);b=max(b,e.price);}
                step=max(step,(b-a)/8);
            }
            Int off=best;
            for(int i=0;i<length;i++){
                Int a=INF;for(auto&e:opts[i])a=min(a,e.price);
                off-=a*counts[i];
            }
            for(int iter=0;iter<80;iter++){
                Int improve=off;
                int g[16][16]{};
                for(int i=0;i<length;i++){
                    Int lo=INF;
                    for(auto&e:opts[i])lo=min(lo,e.price);
                    improve+=lo*counts[i];
                    for(auto&e:opts[i])if(e.price==lo){
                        for(int j=0;j<length;j++)g[i][j]=counts[i]*e.w[deg[j]];
                        break;
                    }
                }
                if(improve>best){best=improve;bestcost=prices;}
                Int dt=max<Int>(1,step>>(iter/7));
                for(int i=0;i<length;i++)for(int j=i;j<length;j++){
                    int W=i==j?D(counts[i]):counts[i]*counts[j];
                    if(!W)continue;
                    Int v=dt*(g[i][j]+(i==j?0:g[j][i])-W)/W;
                    off-=v*W;prices[i][j]+=v;
                    g[i][j]=g[j][i]=int(0);
                    if(v){
                        for(auto&e:opts[i])e.price+=v*e.w[deg[j]];
                        if(i!=j)for(auto&e:opts[j])e.price+=v*e.w[deg[i]];
                    }
                }
            }
        }

        // Re-evaluate only the final feasible weights from the original rows.
        // No minimizer or heuristic accuracy is used as a premise.
        using Big=__int128_t;
        Big verified=-Big(bestbeta)*totalg;
        for(int i=0;i<length;i++){
            for(int j=i;j<length;j++){
                int W=i==j?D(counts[i]):counts[i]*counts[j];
                verified-=Big(bestcost[i][j])*W;
            }
            Big lo=Big(1)<<110;
            for(auto&e:opts[i]){
                Big a=Big(1024)*e.v[k]+Big(bestbeta)*e.g;
                for(int j=0;j<length;j++)a+=Big(bestcost[min(i,j)][max(i,j)])*e.w[deg[j]];
                lo=min(lo,a);
            }
            verified+=lo*counts[i];
        }
        assert(verified==best);
        out.lo[k]=(best+(best>0?1023:0))/1024;
    }
    for(Int &x:out.lo)x=(x+(x>0))/2;
    return out;
}
Map nextSingle(const Map&prev,int n){
    int d[16]{};
    Map out;
    auto rec=[&](auto&&self,int j,int mass,int lo)->void{
        if(j==n){assert(!mass);out.emplace(key(d,n),boundSingle(n,d,prev));return;}
        for(int x=max(lo,D(j+1)-D(n)+mass);x<=min(n-1,mass/(n-j));x++){
            d[j]=x;self(self,j+1,mass-x,x);
        }
    };
    rec(rec,0,D(n),0);return out;
}
int main(){
    const int base=9,limit=12;
    const int number[]={1,1,1,2,4,12,56,456,6880,316153};
    const int states[]={1,1,1,2,4,9,22,59,167,490,1486,4639,14805};
    setQueries();
    vector<Tour> ts(1);
    Map prev;
    for(int n=1;n<=limit;n++){
        auto tic=chrono::steady_clock::now();
        Map next;
        long long nbad=0,fbad=0,exa=0;
        nopts=0;
        if(n<=base){
            vector<Tour> more;
            extensions(ts,n,n<base,[&](auto&T){
                if(n<base)more.push_back(T);
                ++exa;exactSingle(next,T,n);
            });
            ts=std::move(more);
        }else next=nextSingle(prev,n);
        for(auto&z:next){
            State&s=z.second;int j=n-1;int kmax=max(j-2*int(z.first>>(4*j)),2*int(z.first&15)-j);
            int bad=n<=base||kmax==n-1?0:s.check(n,kmax);
            if(bad&&nbad<20){
                cerr<<"bad at n="<<n<<" d ";printKey(z.first,n);

                for(size_t u=0;u<q[n].size();u++)if(q[n][u].root==n&&s.lo[u]<0)
                    cerr<<" r "<<q[n][u].r<<" deficit "<<s.lo[u];
                cerr<<endl;
            }
            nbad+=!!bad;fbad+=bad;

        }
        cout<<"n "<<n<<" forms "<<q[n].size()<<" exact "<<exa<<" states "<<next.size()<<" opts "<<nopts<<" bad "<<nbad<<" bonds "<<fbad<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-tic).count()<<endl;
        if(nbad)return 1;
        if(n<=base)assert(exa==number[n]);
        assert(int(next.size())==states[n]);
        prev=std::move(next);
    }
}
