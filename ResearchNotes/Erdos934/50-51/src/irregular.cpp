// Finite search for Erdős 934, edge counts 50 and 51, cubic roots with K=0 or K=2.
// C++20; no graph library. See the accompanying coverage proof.
// The input parameters are m, K and n (0 for all n). K is 0 or 2.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include <tuple>
#include <utility>
#include <vector>
using namespace std;
using M=uint32_t;
using U=uint64_t;
using Vec=array<int,3>;
using Groups=array<M,3>;
constexpr int MAX=30, HMAX=18;
M bit(int i){return M(1)<<i;}
M low(int n){return bit(n)-1;}
int size_of(M v){return popcount(v);}
int first(M v){return countr_zero(v);}
int take(M &v){int i=first(v);v&=v-1;return i;}
void require(bool p){if(!p)throw logic_error("invariant failure");}

struct Graph{
    M a[MAX]{};
    void add(int u,int v){
        require(u!=v && !(a[u]&bit(v)));
        a[u]|=bit(v); a[v]|=bit(u);
    }
    void del(int u,int v){a[u]^=bit(v); a[v]^=bit(u);}
    M neighbors(M s)const{M y=0;while(s)y|=a[take(s)];return y;}
};

struct Type{int f,c,s,b,p,loss;};
const int weights[]={0,1,3,4,4,4};
vector<Type> types;
void make_types(){
    for(int f=4;f>=0;--f)for(int c=1;c>=0;--c){
        int b=4-f-c;
        for(int s=0;s<=min(1,b);s++){
            int p=b+s;
            int loss=7*p-4*b-f*weights[p];
            require(loss>=0);
            types.push_back({f,c,s,b,p,loss});
        }
    }
}

struct Cells{
    M parts[HMAX]{};
    int n=0;
    void put(M x){if(x)parts[n++]=x;}
    M refine(int x,M nbr,Cells &next)const{
        M row=0;
        for(int i=0;i<n;i++){
            M pool=parts[i]&~bit(x),yes=pool&nbr,no=pool^yes;
            row=(row<<size_of(pool))|(low(size_of(yes))<<size_of(no));
            next.put(yes);next.put(no);
        }
        return row;
    }
};

struct Stats{
    U profiles=0,graphs=0,labels=0,initial=0,trials=0,good=0,ready=0,pairs=0,pass=0,full=0,hits=0;
    void print()const{
        cerr<<" | "<<profiles<<" "<<graphs<<" "<<labels<<" "<<initial<<" "<<trials<<" "<<good<<" "
            <<ready<<" "<<pairs<<" "<<pass<<" "<<full<<" "<<hits<<endl;
    }
};

struct Label{
    Vec a; // ordinary contacts only
    int cover;
};

struct Case{
    int m,n,K,D,R,F,budget,h,t,root,B,Z,numB,spare=0,extra=0;
    M group[3]{};
    int cap[MAX]{};
    Vec total{};
    M base_cubic=0,cubic=0;
    Graph base,graph;
    Stats stats;
    int cl[HMAX]{};
    Type v[HMAX]{};
    M allowed[HMAX]{},code[HMAX]{};
    Cells initial;
    bool same[3][3]{};
    M earlier[MAX]{};
    vector<Label> domains[HMAX][8];
    int order[HMAX]{};
    Label value[HMAX]{};
    M used[3]{},multi[3]{},triple[3]{};
    vector<Groups> menus[3];
    // Each branch has two or three ordinary parents, and possibly
    // an additional shared parent Z which is assigned in advance.
    Case(int mm,int nn,int kk,int dd,int rr):
        m(mm),n(nn),K(kk),D(dd),R(rr),F(4*n-2*m),budget(237-4*m),
        h(n-13+K/2),t(m-39+2*K+D+R),root(h),B(root+4),Z(K?n-1:-1),numB(n-B){
        require(h>=0&&h<=HMAX&&n<MAX&&(K==0||K==2));
        int next=B;
        for(int i=0;i<3;i++){
            base.add(root,root+1+i);
            for(int j=0;j<3-(K&&i<2);j++){
                group[i]|=bit(next);base.add(root+1+i,next++);
            }
            if(K&&i<2)base.add(root+1+i,Z);
        }
        require(next==n-bool(K));
    }
    // Fixed paths out of any cubic vertex are permanent in a valid completion.
    bool local(const Graph& g)const{
        for(M cs=cubic;cs;){
            int x=take(cs);
            M a=g.a[x],b=0;
            if(a&cubic)return false;
            int k=0;
            for(M as=a;as;){
                M more=g.a[take(as)]&~bit(x);
                if(more&a)return false;
                k+=2*size_of(more&b);
                if(k>K)return false;
                b|=more;
            }
            int d=size_of(b&cubic);
            if(k==K && d>D)return false;
            int twice=0;
            for(M bs=b;bs;)twice+=size_of(g.a[take(bs)]&b);
            if(7*(k+d)+5*twice>budget)return false;
            if(k==K && d==D && twice>2*R)return false;
        }
        return true;
    }
    bool possible(const Graph& g,int fixed)const{
        if(!local(g))return false;
        Graph over=g;
        for(int i=0;i<3;i++)if(!(fixed&(1<<i))){
            for(M ps=group[i];ps;)over.a[take(ps)]|=used[i];
            for(M ts=used[i];ts;)over.a[take(ts)]|=group[i];
        }
        // Every pair of fixed edges has intersecting closed edge neighborhoods.
        // In the upper graph the neighborhoods can only be enlarged.
        M far[MAX];
        for(int i=0;i<n;i++)far[i]=low(n)&~(bit(i)|over.a[i]|over.neighbors(over.a[i]));
        for(int x=0;x<n;x++)for(M e=g.a[x]&low(x);e;){
            int y=take(e);
            M outside=far[x]&far[y];
            for(M f=outside;f;)if(g.a[take(f)]&outside)return false;
        }
        return true;
    }
    Graph attach(Graph g,int i,const Groups& sets)const{
        int j=0;
        for(M ps=group[i];ps;){
            int p=take(ps);
            for(M u=sets[j++];u;)g.add(p,take(u));
        }
        return g;
    }
    void split(int i,M parents,int j,M once,M twice,M three,Groups &sets){
        if(!parents){
            require(!(once|twice|three));
            stats.trials++;
            auto g=attach(graph,i,sets);
            if(possible(g,1<<i)){
                menus[i].push_back(sets);stats.good++;
            }
            return;
        }
        int p=take(parents);
        M force=parents==0?once:(size_of(parents)==1?twice:three);
        if(size_of(force)>cap[p])return;
        M free=once^force;
        int extra_count=cap[p]-size_of(force);
        for(M y=free;;y=(y-1)&free){
            if(size_of(y)==extra_count){
                M kids=y|force;
                bool ok=true;
                for(M prev=earlier[p];prev;){
                    int q=take(prev);
                    if(sets[q-first(group[i])]>kids)ok=false;
                }
                if((cubic&bit(p))&&(kids&cubic))ok=false;
                if(ok){
                    sets[j]=kids;
                    split(i,parents,j+1,once&~(kids&~twice),twice&~(kids&~three),three&~kids,sets);
                }
            }
            if(!y)break;
        }
    }

    void evaluate(){
        stats.labels++;
        if(!possible(graph,0))return;
        stats.initial++;
        Vec ids{0,1,2};
        sort(ids.begin(),ids.end(),[&](int a,int b){
            return pair{size_of(used[a]),a}<pair{size_of(used[b]),b};
        });
        for(int i:ids){
            menus[i].clear();Groups sets{};
            split(i,group[i],0,used[i],multi[i],triple[i],sets);
            if(menus[i].empty())return;
        }
        stats.ready++;
        sort(ids.begin(),ids.end(),[&](int a,int b){
            return pair{menus[a].size(),a}<pair{menus[b].size(),b};
        });
        auto [i,j,k]=ids;
        for(auto &x:menus[i]){
            auto a=attach(graph,i,x);
            for(auto &y:menus[j]){
                stats.pairs++;
                auto b=attach(a,j,y);
                if(!possible(b,7^(1<<k)))continue;
                stats.pass++;
                for(auto &z:menus[k]){
                    auto c=attach(b,k,z);
                    stats.full++;
                    for(int u=0;u<n;u++)
                        require(size_of(c.a[u])==4-int(bool(cubic&bit(u))));
                    if(!possible(c,7))continue;
                    stats.hits++;
                    cout<<"hit "<<m<<" "<<n;
                    for(int u=0;u<n;u++)cout<<" "<<c.a[u];
                    cout<<endl;
                }
            }
        }
    }

    // Lexicographic ordering applies only to branch swaps that literally
    // preserve the chosen base, including every parent degree.
    void color(int depth,M seen,Vec left,int eq){
        if(depth==h){
            require(left==Vec{});evaluate();return;
        }
        int x=order[depth];
        int must=0;
        for(M s=graph.a[x]&seen;s;)must|=7^value[take(s)].cover;
        M future=graph.a[x]&low(h)&~seen;
        for(auto &l:domains[x][must]){
            bool ok=true; int ne=eq;
            for(int i=0;i<3;i++){
                if(l.a[i]>left[i])ok=false;
                for(int j=0;j<i;j++)if(eq&(1<<(i*3+j))){
                    if(l.a[j]>l.a[i])ok=false;
                    if(l.a[j]!=l.a[i])ne^=1<<(i*3+j);
                }
            }
            for(M u=future;u&&ok;)if(domains[take(u)][7^l.cover].empty())ok=false;
            if(!ok)continue;
            Vec rem=left;
            for(int i=0;i<3;i++){
                rem[i]-=l.a[i];
                if(l.a[i]>=1)used[i]|=bit(x);
                if(l.a[i]>=2)multi[i]|=bit(x);
                if(l.a[i]>=3)triple[i]|=bit(x);
            }
            value[x]=l;
            color(depth+1,seen|bit(x),rem,ne);
            for(int i=0;i<3;i++){
                used[i]&=~bit(x);multi[i]&=~bit(x);triple[i]&=~bit(x);
            }
        }
    }
    void labeled(){
        stats.graphs++;
        M seen=0;
        for(int k=0;k<h;k++){
            int best=-1,score=-100;
            for(M u=low(h)&~seen;u;){
                int x=take(u);
                int w=5*size_of(graph.a[x]&seen)-2*v[x].p+v[x].f;
                if(w>score){best=x;score=w;}
            }
            order[k]=best;seen|=bit(best);
        }
        int eq=0;
        for(int i=0;i<3;i++)for(int j=0;j<i;j++)if(same[i][j])eq|=1<<(3*i+j);
        color(0,0,total,eq);
    }

    // Is a lexicographically greater upper triangle already certified
    // using just the completed rows as images of the prefix?
    bool better(int pos,int done,const Cells &cells)const{
        if(pos==done)return false;
        M tested=0;
        for(M xs=cells.parts[0]&low(done);xs;){
            int x=take(xs);
            bool twin=false;
            for(M ts=tested;ts;){
                int y=take(ts);
                if(!((graph.a[x]^graph.a[y])&~(bit(x)|bit(y))))twin=true;
            }
            if(twin)continue;
            tested|=bit(x);
            Cells next;
            M row=cells.refine(x,graph.a[x],next);
            if(row>code[pos] || (row==code[pos]&&better(pos+1,done,next)))return true;
        }
        return false;
    }
    void row(int x,const Cells& cells,int from,int want,M chosen){
        if(want==0){
            for(M s=chosen;s;)graph.add(x,take(s));
            Cells next;
            code[x]=cells.refine(x,graph.a[x],next);
            if(local(graph)&&!better(0,x+1,initial))outer(x+1,next);
            for(M s=chosen;s;)graph.del(x,take(s));
            return;
        }
        for(int j=from;j<cells.n;j++){
            M pool=cells.parts[j]&~bit(x);
            if(!pool)continue;
            int y=first(pool);
            if(!(allowed[x]&bit(y)) || size_of(graph.a[y]&low(h))>=v[y].f)continue;
            M selected=0;
            for(int k=1;k<=want&&pool;k++){
                selected|=bit(take(pool));
                row(x,cells,j+1,want-k,chosen|selected);
            }
        }
    }
    void outer(int x,const Cells& cells){
        if(x==h || !v[x].f){
            for(int i=0;i<h;i++)require(size_of(graph.a[i]&low(h))==v[i].f);
            labeled();return;
        }
        require(first(cells.parts[0])==x);
        int need=v[x].f-size_of(graph.a[x]&low(h));
        require(need>=0);
        row(x,cells,0,need,0);
    }
    void prepare(){
        int small=0,zero=0,large=0;
        for(int x=0;x<h;x++){
            if(v[x].p<=1)small+=v[x].f;
            if(v[x].p==0)zero+=v[x].f;
            if(v[x].p>=3)large+=v[x].f;
            allowed[x]=0;
            for(int y=0;y<h;y++)if(x!=y && !(v[x].c&&v[y].c) && v[x].p+v[y].p>=3 && v[y].f)
                allowed[x]|=bit(y);
            if(size_of(allowed[x])<v[x].f)return;
        }
        if(small>t||zero>large)return;
        graph=base;cubic=base_cubic;
        initial=Cells{};
        for(int i=0;i<h;){
            int j=i+1;while(j<h && cl[i]==cl[j])j++;
            initial.put(low(j)^low(i));i=j;
        }
        for(int x=0;x<h;x++){
            if(v[x].c)cubic|=bit(x);
            if(v[x].s)graph.add(x,Z);
            for(auto &pool:domains[x])pool.clear();
            int cnt=v[x].b-v[x].s;
            for(int a=0;a<=cnt;a++)for(int b=0;b<=cnt-a;b++){
                Vec parts{a,b,cnt-a-b};
                int mask=v[x].s?3:0;bool ok=true;
                for(int i=0;i<3;i++){
                    if(parts[i]>size_of(group[i]))ok=false;
                    if(parts[i])mask|=1<<i;
                }
                if(ok)for(int j=0;j<8;j++)if((j&mask)==j)domains[x][j].push_back({parts,mask});
            }
            if(domains[x][0].empty())return;
        }
        require(size_of(cubic)==F);
        if(!local(graph))return;
        stats.profiles++;
        outer(0,initial);
    }
    void profiles(int pos,int next,int degrees,int cs,int special,int credit){
        int rem=h-pos;
        if(credit<0||cs<0||cs>rem||special<0||special>rem||degrees<0||degrees>4*rem-cs-special)return;
        if(!rem){prepare();return;}
        for(int i=next;i<int(types.size());i++){
            auto w=types[i];
            if(w.f*rem<degrees)break;
            if(w.s&&!special)continue;
            cl[pos]=i;v[pos]=w;
            profiles(pos+1,i,degrees-w.f,cs-w.c,special-w.s,credit-w.loss);
        }
    }

    // Generate the orbit of each labeled base using adjacent swaps
    // inside a branch and swaps between equal-size branches.
    struct Base{
        M cub=0;
        array<pair<int,int>,3> links{{{-1,-1},{-1,-1},{-1,-1}}};
        auto operator<=>(const Base&)const=default;
    };
    using Perm=array<int,MAX>;
    Base renamed(Base b,const Perm &p)const{
        Base q;
        for(M xs=b.cub;xs;)q.cub|=bit(p[take(xs)]);
        for(int j=0;j<R;j++){
            auto [x,y]=b.links[j];q.links[j]=minmax(p[x],p[y]);
        }
        require(R>=0&&R<=3);
        for(int j=1;j<R;++j)
            for(int i=j;i>0&&q.links[i]<q.links[i-1];--i)swap(q.links[i],q.links[i-1]);
        return q;
    }
    Perm interchange(int i,int j)const{
        Perm p{};iota(p.begin(),p.end(),0);
        M a=group[i],b=group[j];require(size_of(a)==size_of(b));
        while(a)swap(p[take(a)],p[take(b)]);
        return p;
    }
    set<Base> visited;
    vector<Perm> generators;
    void claim(const Base& b){
        vector<Base> stack{b};visited.insert(b);
        while(!stack.empty()){
            auto seed=stack.back();stack.pop_back();
            for(auto &p:generators){
                auto child=renamed(seed,p);
                if(visited.insert(child).second)stack.push_back(child);
            }
        }
    }
    void work(Base b){
        if(visited.contains(b))return;
        claim(b);
        base_cubic=bit(root)|b.cub;cubic=base_cubic;
        for(int j=0;j<R;j++)base.add(b.links[j].first,b.links[j].second);
        bool ok=local(base);
        for(int p=B;p<n;p++){
            cap[p]=4-size_of(base.a[p])-int(bool(bit(p)&b.cub));
            if(cap[p]<0)ok=false;
        }
        spare=K?cap[Z]:0;extra=K?2-spare:0;
        int credit=budget-7*(K+D+extra)-10*R;
        if(ok && credit>=0){
            for(int i=0;i<3;i++){
                total[i]=0;
                for(int j=0;j<i;j++)same[i][j]=size_of(group[i])==size_of(group[j])&&renamed(b,interchange(i,j))==b;
                for(M ps=group[i];ps;){
                    int p=take(ps);
                    total[i]+=cap[p];earlier[p]=0;
                    for(M qs=group[i]&low(p);qs;){
                        int q=take(qs);
                        if(cap[p]==cap[q]&&!((base.a[p]^base.a[q])&~(bit(p)|bit(q))))earlier[p]|=bit(q);
                    }
                }
            }
            require(accumulate(total.begin(),total.end(),spare)==27-2*K-D-2*R);
            stats=Stats{};
            profiles(0,0,2*t,F-1-D,spare,credit);
            cerr<<m<<" "<<n<<" "<<K<<" "<<D<<" "<<R<<" "<<(b.cub>>B);
            for(auto [x,y]:b.links)cerr<<" "<<(x<0?-1:x-B)<<" "<<(y<0?-1:y-B);
            stats.print();
        }
        for(int j=0;j<R;j++)base.del(b.links[j].first,b.links[j].second);
    }
    void run(){
        for(int i=0;i<3;i++){
            for(int j=0;j<i;j++)if(size_of(group[i])==size_of(group[j]))generators.push_back(interchange(i,j));
            for(M ps=group[i];size_of(ps)>=2;){
                Perm p{};iota(p.begin(),p.end(),0);int x=take(ps);
                swap(p[x],p[first(ps)]);generators.push_back(p);
            }
        }
        vector<pair<int,int>> pairs;
        for(int x=B;x<n;x++)for(int y=x+1;y<n;y++)pairs.emplace_back(x,y);
        for(M d=0;d<bit(numB);d++)if(size_of(d)==D){
            Base b;b.cub=d<<B;
            if(!R){work(b);continue;}
            for(int i=0;i<int(pairs.size());i++){
                b.links[0]=pairs[i];
                if(R==1){work(b);continue;}
                for(int j=i+1;j<int(pairs.size());j++){b.links[1]=pairs[j];if(R==2){work(b);continue;}
                    for(int k=j+1;k<int(pairs.size());k++){b.links[2]=pairs[k];work(b);}}
            }
        }
    }
};
int main(int argc,char**argv){
    require(argc>=3);
    int m=atoi(argv[1]),K=atoi(argv[2]),only=argc>3?atoi(argv[3]):0;
    require((m==50||m==51)&&(K==0||K==2));
    make_types();
    cerr<<"m n K D R cubicMask a b c d e f | profiles graphs labels initial trials good ready pairs pass full hits\n";
    for(int n=26;n<=28;n++)if(!only||n==only){
        int F=4*n-2*m;
        for(int D=0;D<=5;D++)for(int R=0;R<=3;R++){
            if(K==0 && (9*F>(n-F)*(3+D)))continue;
            if(7*(K+D)+10*R>237-4*m || D>F-1)continue;
            Case(m,n,K,D,R).run();
        }
    }
    cerr<<"done "<<m<<" "<<K<<" "<<only<<endl;
}

