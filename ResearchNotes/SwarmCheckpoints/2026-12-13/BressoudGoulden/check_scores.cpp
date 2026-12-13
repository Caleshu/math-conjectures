// Arbitrary tournaments of total multiplicity up to 12. See FiniteScores.md.
// Requires the all-distinct result of check_symmetric.cpp. Build with -ftrapv.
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
constexpr int NMAX=12;
constexpr int MAXD=70;
constexpr Int INF=Int(1)<<57;
Key key(const int *a,int n){
    Key z=0;
    for(int i=0;i<n;i++)z=(z<<4)|a[i];
    return z;
}
void printKey(Key z,int n) {
   for(int j=n-1;j>=0;j--)cerr<<int(z>>(4*j)&15)<<" ";
}

#include <map>
#include <numeric>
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

struct Cell{
    vector<Int> l,h;
    Cell()=default;
    Cell(int D):l(2*(D+3),INF),h(2*(D+3),-INF){}
    void update(const Int*f,int D){
        bool fall=false;
        Int last=0;
        for(int j=0;j<=D+2;j++){
            Int z=(j>D?0:f[j])-(j==0||j>D+1?0:f[j-1]);
            if(z<0)fall=true;
            if(z>0&&fall){cerr<<"direct counterexample"<<endl;abort();}
            l[j]=min(l[j],z);h[j]=max(h[j],z);
            l[j+D+3]=min(l[j+D+3],last-z);h[j+D+3]=max(h[j+D+3],last-z);
            last=z;
        }
    }
    void tighten(int D,bool symmetric){
        int sz=D+3;
        auto fix=[&](int i,Int a,Int b){
            l[i]=max(l[i],a);h[i]=min(h[i],b);assert(l[i]<=h[i]);
        };
        for(int iter=0;iter<2;iter++){
            if(symmetric){
                for(int j=0;j<=D+1;j++)fix(j,-h[D+1-j],-l[D+1-j]);
                for(int j=0;j<=D+2;j++)fix(sz+j,l[sz+D+2-j],h[sz+D+2-j]);
                if(D%2)fix((D+1)/2,0,0);
                for(int j=0;j<=D/2;j++){
                    fix(j,0,INF);
                    fix(D+1-j,-INF,0);
                }
            }
            for(int j=1;j<sz;j++)fix(j,l[j-1]-h[sz+j],h[j-1]-l[sz+j]);
            for(int j=sz-2;j>=0;j--)fix(j,l[j+1]+l[sz+j+1],h[j+1]+h[sz+j+1]);
            for(int j=1;j<sz;j++)fix(sz+j,l[j-1]-h[j],h[j-1]-l[j]);
        }
    }
    bool ok()const{
        int sz=int(l.size())/2;
        int a=sz,b=-1;
        for(int k=0;k<sz;k++){
            if(l[k]<0)a=min(a,k);
            if(h[k]>0)b=k;
        }
        for(int k=a+1;k<=b;k++)if(l[sz+k]<0)return false;
        return true;
    }
};

using Table=unordered_map<Key,Cell>;
struct Family{
    int r=0,N=0,D=0;
    Tour a{};
    Table table;
    Family()=default;
    Family(const int*b,int n):r(n){
        for(int i=0;i<r;i++){a[i]=b[i];D+=N*a[i];N+=a[i];}
    }
};
using Layer=map<Key,Family>;
Int g[14][14][72];
void init(){
    for(int h=0;h<=NMAX;h++)for(int w=0;w<=NMAX-h;w++){
        if(!h||!w){g[h][w][0]=1; continue;}
        for(int k=0;k<=h*w;k++)g[h][w][k]=g[h][w-1][k]+(k<w?0:g[h-1][w][k-w]);
    }
}
long long directcount=0,nopts=0;
void exact(Family& dest,const Tour&T,const int*a){
    int n=dest.r;
    int total[1<<10]{},degree[1<<10]{};
    Int f[1<<10][MAXD];
    f[0][0]=1;
    for(int s=1;s<(1<<n);s++){
        int i=__builtin_ctz(s),u=s&(s-1);
        total[s]=total[u]+a[i];degree[s]=degree[u]+a[i]*total[u];
    }
    int mask=(1<<n)-1;
    for(int s=1;s<=mask;s++){
        Int* y=f[s];
        fill(y,y+degree[s]+1,0);
        for(int b=s;b;b&=b-1){
            int i=__builtin_ctz(b),u=s^(1<<i),d=total[s&T[i]];
            Int *p=f[u];
            int w=total[u],h=a[i]-1;
            for(int j=0;j<=degree[u];j++)y[d+j]+=p[j];
            for(int k=1;k<=w*h;k++){
                Int c=g[h][w][k];
                for(int j=0;j<=degree[u];j++)y[d+j+k]+=c*p[j];
            }
        }
    }
    ++directcount;
    int d[16];for(int i=0;i<n;i++)d[i]=16*a[i]+total[T[i]];
    sort(d,d+n);for(int i=0;i<n;i++)d[i]&=15;
    Cell&c=dest.table.try_emplace(key(d,n),dest.D).first->second;
    assert(degree[mask]==dest.D);
    c.update(f[mask],dest.D);
}
Tour unpack(Key z,int n){
    Tour r{};
    for(int i=n-1;i>=0;i--){r[i]=int(z&15);z>>=4;}
    return r;
}
void seed(Family &v,const Layer&prev){
    int n=v.r,r=n-1,a=v.a[r];const Family &C=prev.at(key(v.a.data(),r));
    for(const auto&x:C.table){
        Tour d=unpack(x.first,r);
        int a0[16]{};
        for(int j=0;j<r;j++)a0[j]=d[j];
        auto rec=[&](auto&&self,int j,int sum)->void{
            if(j==r){
                int t[16];
                for(int k=0;k<r;k++)t[k]=16*v.a[k]+a0[k];
                t[r]=16*a+sum;sort(t,t+n);
                for(int k=0;k<n;k++)t[k]&=15;
                v.table.try_emplace(key(t,n),v.D);
                return;
            }
            int k=j+1;
            while(k<r&&v.a[k]==v.a[j]&&d[k]==d[j])k++;
            for(int l=0;l<=k-j;l++){
                for(int i=j;i<k;i++)a0[i]=d[i]+(i<j+l?0:a);
                self(self,k,sum+l*v.a[j]);
            }
        };
        rec(rec,0,0);
    }
}
struct Option{
    Int price,original; const Cell* child;
    array<int,16> wins{};
};
struct Row{
    int count,w,d;
    vector<Option> opts;
};
int classes(const Family& v,Tour d,const Layer&prev,Row*z){
    int n=v.r,r=n-1;
    int len=0;

    for(int j=0;j<n;){
        int k=j+1;
        while(k<n&&v.a[j]==v.a[k]&&d[j]==d[k])k++;
        z[len].count=k-j;z[len].w=v.a[j];z[len].d=d[j];len++;j=k;
    }
    for(int i=0;i<len;i++){
        Row&r0=z[i];
        int b=r0.w;
        int l[16]{},a[16]{},w=0;
        for(int j=0;j<len;j++)for(int k=0;k<z[j].count-(i==j);k++)a[w++]=z[j].w;
        assert(w==r);
        const auto&c=prev.at(key(a,r));
        Option opt{};
        auto rec=[&](auto&&self,int j,int k,int need)->void{
            if(j==len){
                if(need)return;
                int t[16];copy(l,l+r,t);
                for(int x=0,y;x<r;x=y){
                    y=x+1;while(y<r&&a[x]==a[y])y++;
                    sort(t+x,t+y);
                }
                auto it=c.table.find(key(t,r));
                if(it!=c.table.end()){
                    opt.child=&it->second;r0.opts.push_back(opt);++nopts;
                }
                return;
            }
            int m=z[j].count-(i==j);
            for(int x=z[j].d<b?m:0;x<=m&&z[j].w*x<=need;x++){
                if(x&&z[j].d>c.N-z[j].w)continue;
                opt.wins[j]=x;
                for(int u=0;u<m;u++)l[k+u]=z[j].d-(u<x?0:b);
                self(self,j+1,k+m,need-z[j].w*x);
            }
        };
        rec(rec,0,0,r0.d);
        assert(!r0.opts.empty());
    }
    return len;
}

struct Inter{Int lo=0,hi=0;
    void add(Int c,const Cell&child,int index){
        lo+=c*(c>=0?child.l[index]:child.h[index]);
        hi+=c*(c>=0?child.h[index]:child.l[index]);
    }
    void intersect(Inter a){
        lo=max(lo,a.lo);hi=min(hi,a.hi);assert(lo<=hi);
    }
};
pair<Inter,Inter> smooth(const Cell&child,int b,int w,int sz,int k){
    Inter f,c,u;
    if(k<0||k>=sz+b*w)return {f,c};
    if(!b){
        return {{child.l[k],child.h[k]},{child.l[k+sz],child.h[k+sz]}};
    }
    auto G=[&](int t){return t<0||t>b*w?Int(0):g[b][w][t];};
    auto H=[&](int t){return G(t-1)-G(t);};
    if(sz==D(w)+3){
        for(int j=0;j*2<sz-2;j++){
            int r=sz-2-j;
            f.add(G(k-j)-G(k-r),child,j);
            u.add(H(k-j)-H(k-r),child,j);
        }
        for(int j=0;j*2<=sz-1;j++){
            int r=sz-1-j;
            c.add(G(k-j)+(r==j?0:G(k-r)),child,sz+j);
        }
    }else{
        for(int j=max(0,k-b*w-1);j<=min(k,sz-1);j++){
            f.add(G(k-j),child,j);
            u.add(H(k-j),child,j);
            c.add(G(k-j),child,sz+j);
        }
    }
    c.intersect(u);
    return {f,c};
}
constexpr Int MULT=4096;
Int adjust(Row*z,int len,int F,int j,int type,int N,int num_iter){
    for(int i=0;i<len;i++){
        auto&r=z[i];int w=N-r.w,b=r.w-1,sz=F-r.w*w;
        int p=j-r.d;
        for(auto&e:r.opts){
            auto a=smooth(*e.child,b,w,sz,p);
            e.price=e.original=MULT*(type==0?a.first.lo:type==1?-a.first.hi:a.second.lo);
        }
    }
    Int constant=0,penalty[16][16]{};
    for(int step=0;step<num_iter;step++)for(int h=0;h<len;h++)for(int k=h;k<len;k++){
        int i=step%2?len-1-k:h,jj=step%2?len-1-h:k;
        int s=z[i].count,t=(i==jj?0:z[jj].count);
        if(!t&&s==1)continue;
        int r=t?t:s-1;
        Int a[16],b[16];
        fill(a,a+r+1,INF);fill(b,b+s+1,INF);
        for(auto&e:z[i].opts)a[e.wins[jj]]=min(a[e.wins[jj]],e.price);
        if(t)for(auto&e:z[jj].opts)b[e.wins[i]]=min(b[e.wins[i]],e.price);
        int W=t?s*t:D(s);
        auto eval=[&](Int x){
            Int g=INF,h=0;
            for(int l=0;l<=r;l++)if(a[l]<INF)g=min(g,a[l]+x*l);
            if(t){
                h=INF;for(int l=0;l<=s;l++)if(b[l]<INF)h=min(h,b[l]+x*l);
            }
            return s*g+t*h-W*x;
        };
        Int peak=eval(0),cost=0;
        auto check=[&](Int*pr,int u){
            for(int l=0;l<u;l++)if(pr[l]!=INF)for(int m=l+1;m<=u;m++)if(pr[m]!=INF){
                Int x=(pr[l]-pr[m])/(m-l),a=eval(x);
                if(a>peak)peak=a,cost=x;
            }
        };
        check(a,r);if(t)check(b,s);
        if(cost){
            for(auto&e:z[i].opts)e.price+=cost*e.wins[jj];
            if(t)for(auto&e:z[jj].opts)e.price+=cost*e.wins[i];
            constant-=cost*W;
            penalty[i][jj]+=cost;
        }
    }
    for(int i=0;i<len;i++){
        Int a=INF;
        for(auto&e:z[i].opts)a=min(a,e.price);
        constant+=a*z[i].count;
    }
    // Recompute the exact bound from the chosen penalties alone.
    using Big=__int128_t;
    Big verified=0;
    for(int i=0;i<len;i++){
        for(int j=i;j<len;j++)
            verified-=Big(penalty[i][j])*(i==j?D(z[i].count):z[i].count*z[j].count);
        Big best=Big(1)<<110;
        for(auto&e:z[i].opts){
            Big p=e.original;
            for(int j=0;j<len;j++)p+=Big(penalty[min(i,j)][max(i,j)])*e.wins[j];
            best=min(best,p);
        }
        verified+=best*z[i].count;
    }
    assert(verified==constant);
    return (constant+(constant>0?MULT-1:0))/MULT;
}
int target;
void calc(Family&v,const Layer&prev){
    seed(v,prev);assert(!v.table.empty());
    long long bad=0;
    for(auto&kv:v.table){
        Tour d=unpack(kv.first,v.r);Row z[16];int len=classes(v,d,prev,z);
        Cell&c=kv.second;
        Int *l=c.l.data(),*h=c.h.data();
        int V=v.D+3;
        fill(l,l+2*V,0);fill(h,h+2*V,0);
        for(int i=0;i<len;i++){
            Row &r=z[i];
            int b=r.w,u=b-1,w=v.N-b,sz=V-b*w;
            Int lo[2*MAXD],hi[2*MAXD];
            fill(lo,lo+2*V,INF);fill(hi,hi+2*V,-INF);
            for(auto&o:r.opts){
                const Int* x=o.child->l.data();
                const Int* y=o.child->h.data();
                assert(int(o.child->l.size())==2*sz);
                if(!u){
                    for(int k=0;k<sz;k++){
                        lo[k]=min(lo[k],x[k]);hi[k]=max(hi[k],y[k]);
                        lo[k+V]=min(lo[k+V],x[k+sz]);hi[k+V]=max(hi[k+V],y[k+sz]);
                    }
                }else{
                    for(int k=0;k<sz+u*w;k++){
                        auto a=smooth(*o.child,u,w,sz,k);
                        lo[k]=min(lo[k],a.first.lo);hi[k]=max(hi[k],a.first.hi);
                        lo[V+k]=min(lo[V+k],a.second.lo);hi[V+k]=max(hi[V+k],a.second.hi);
                    }
                }
            }
            for(int k=0;k<sz+u*w;k++){
                l[k+r.d]+=r.count*lo[k];h[k+r.d]+=r.count*hi[k];
                l[V+k+r.d]+=r.count*lo[V+k];h[V+k+r.d]+=r.count*hi[V+k];
            }
        }
        c.tighten(v.D,v.N==v.r);
        if(!c.ok()||v.N<target){
            int a=V,b=-1;
            for(int j=0;j<V;j++){
                if(l[j]<0)a=min(a,j);
                if(h[j]>0)b=j;
            }
            if(v.N<target){a=max(0,v.D/2-5);b=min(V-1,v.D/2+6);}
            for(int j=a;j<=b;j++){
                if(v.N<target||l[j]<0)l[j]=max(l[j],adjust(z,len,V,j,0,v.N,2));
                if(v.N<target||h[j]>0)h[j]=min(h[j],-adjust(z,len,V,j,1,v.N,2));
                if(v.N<target||l[V+j]<0)l[V+j]=max(l[V+j],adjust(z,len,V,j,2,v.N,2));
            }
            c.tighten(v.D,v.N==v.r);
        }
        if(!c.ok()){
            if(bad++<1){
                cerr<<"fail d ";printKey(kv.first,v.r);for(int j=0;j<=v.D+1;j++){
                    if(l[j]<0&&h[j]>0)cerr<<j<<"("<<l[j]<<","<<h[j]<<";"<<l[V+j]<<") ";
                }
                cerr<<endl;
            }
        }
    }
    cout<<"profile ";for(int i=0;i<v.r;i++)cout<<v.a[i];cout<<" states "<<v.table.size()<<" bad "<<bad<<" opts "<<nopts<<endl;
    assert(bad==0);
}
int main(){
    const int base=8,limit=12;
    const int number[]={1,1,1,2,4,12,56,456,6880};
    long long nkeys=0;
    target=limit;init();
    vector<Tour> ts(1);
    Layer prev;
    for(int n=1;n<=limit-1;n++){
        auto tic=chrono::steady_clock::now();
        if(n<=base){
            vector<Tour> more;
            extensions(ts,n,true,[&](auto&T){more.push_back(T);});
            ts=std::move(more);assert((int)ts.size()==number[n]);
        }
        Layer next;
        nopts=0;directcount=0;
        int L=limit;
        int a[16]{};
        auto rec=[&](auto&&self,int j,int low,int room)->void{
            if(j==n){
                ++nkeys;Key k=key(a,n);
                Family v(a,n);
                if(n<=base){
                    int p[16];copy(a,a+n,p);
                    do{for(auto&T:ts)exact(v,T,p);}while(next_permutation(p,p+n));
                }else if(n==base+1&&v.N==n){
                    extensions(ts,n,false,[&](auto&T){exact(v,T,a);});
                }else calc(v,prev);
                if(n>=base&&v.N<limit)next.emplace(k,std::move(v));
                return;
            }
            for(int t=low;t*(n-j)<=room;t++){a[j]=t;self(self,j+1,t,room-t);}
        };
        rec(rec,0,1,L);
        cout<<"n "<<n<<" direct "<<directcount<<" families "<<next.size()<<" seconds "<<chrono::duration<double>(chrono::steady_clock::now()-tic).count()<<endl;
        prev=std::move(next);
    }
    cout<<"profiles "<<nkeys<<" plus the all-distinct profile of size 12"<<endl;
    assert(nkeys==270); // sum of p(j) for 1..12 minus one
}
