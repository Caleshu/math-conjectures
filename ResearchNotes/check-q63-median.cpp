// Independent finite audit of the three-probe median proof.
// g++ -O3 -std=c++20 -Wall -Wextra -pedantic check_q63_median.cpp -o check_q63_median
// ./check_q63_median
// ./check_q63_median --cubic8   (optional larger test)
// Standard C++20 only. Every nonempty pre-probe set, base, distinguished point,
// minimizing median, simultaneous answer and possible subsequent stay/move is checked.
// Default graphs are labelled, simple, connected, subcubic and of orders 2 through 6.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <string>
using Mask=unsigned;
constexpr int MaxN=8;
using Row=std::array<Mask,MaxN>;
struct Counts {
    std::uint64_t graphs=0,cubic=0,positions=0,actions=0,answers=0,
                  unresolved=0,coincident=0,multiple_medians=0,
                  equality=0,sharp=0,stationary=0,hit=0,ambiguous_steps=0;
};
void test(bool b,const char *label) { if(!b)throw std::runtime_error(label); }
constexpr Mask bit(int i){return 1u<<i;}
int size(Mask x){return std::popcount(x);}
struct Graph {
    int n;
    Row adj{};
    int D[MaxN][MaxN]{};
    Mask legal[MaxN][MaxN]{}, sphere[MaxN][MaxN]{}, ball[MaxN][MaxN]{};
    Mask grow[1<<MaxN]{}, medians[1<<MaxN]{};
    explicit Graph(int order):n(order){}
    bool prepare(){
        for(int i=0;i<n;i++) if(size(adj[i])>3)return false;
        for(int i=0;i<n;i++) for(int j=0;j<n;j++)
            D[i][j]=i==j?0:(adj[i]&bit(j))?1:n;
        for(int k=0;k<n;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)
            D[i][j]=std::min(D[i][j],D[i][k]+D[k][j]);
        for(int x=0;x<n;x++) if(D[0][x]==n)return false;
        for(int p=0;p<n;p++){
            for(int x=0;x<n;x++){
                sphere[p][D[p][x]]|=bit(x);
                // legal[p][w] is the set of all targets allowing p to report w.
                for(int w=0;w<n;w++) {
                    if((p==w&&x==p)||((adj[p]&bit(w))&&D[p][x]==D[w][x]+1))
                        legal[p][w]|=bit(x);
                }
            }
            Mask u=0;
            for(int r=0;r<n;r++)ball[p][r]=u|=sphere[p][r];
        }
        for(Mask S=1;S<bit(n);S++){
            grow[S]=S;
            for(int i=0;i<n;i++)if(S&bit(i))grow[S]|=adj[i];
            int best=1000;
            for(int v=0;v<n;v++){
                int sum=0;
                for(int x=0;x<n;x++) if(S&bit(x))sum+=D[v][x];
                if(sum<best){best=sum;medians[S]=0;}
                if(sum==best)medians[S]|=bit(v);
            }
        }
        return true;
    }
    void verify(Counts& c) const {
        ++c.graphs;
        bool regular=true;
        for(int i=0;i<n;i++)regular&=size(adj[i])==3;
        c.cubic+=regular;
        for(int p=0;p<n;p++)for(int x=0;x<n;x++){
            int z=0;
            for(int w=0;w<n;w++)if(legal[p][w]&bit(x))z++;
            test(z>=1,"missing answer");
            c.ambiguous_steps+=z>1;
        }
        for(Mask P=1;P<bit(n);P++)for(int a=0;a<n;a++){
            ++c.positions;
            int r=n-1;
            while((P&sphere[a][r])==0)r--;
            Mask T=P&sphere[a][r];
            const int k=size(T);
            if(r<=1){
                for(int b=0;b<n;b++)test(size(P&legal[a][b])<=1,"base case");
                continue;
            }
            for(int y=0;y<n;y++)if(T&bit(y)){
                Mask S=T&~bit(y);
                // With S empty, a placeholder equal to a adds no probe.
                Mask M=S?medians[S]:bit(a);
                c.multiple_medians+=size(M)>1;
                for(int m=0;m<n;m++)if(M&bit(m)){
                    ++c.actions;
                    c.coincident+=S!=0&&(m==a||m==y);
                    for(int b=0;b<n;b++)if(legal[a][b]&P)
                    for(int z=0;z<n;z++)if(legal[y][z]&P&legal[a][b])
                    for(int w=0;w<n;w++){
                        if((m==a&&w!=b)||(m==y&&w!=z))continue;
                        Mask Q=P&legal[a][b]&legal[y][z]&legal[m][w];
                        if(!Q)continue;
                        ++c.answers;
                        if(a==b||z==y||m==w){test(size(Q)==1,"hit");++c.hit;continue;}
                        if(S){
                            int left=size(S&legal[m][w]);
                            test(2*left<=size(S),"median lemma");
                            c.equality+=2*left==size(S);
                        }
                        test(2*size(Q&T)<k,"strict half");
                        test((Q&~ball[b][r-1])==0,"post radius");
                        if(size(Q)==1)continue;
                        ++c.unresolved;
                        Mask next=grow[Q];
                        c.stationary+=size(Q);
                        test((next&~ball[b][r])==0,"pre radius");
                        Mask outer=next&sphere[b][r];
                        for(int x=0;x<n;x++)if(Q&bit(x)){
                            Mask step=(adj[x]|bit(x))&sphere[b][r];
                            if(step)test((T&bit(x))!=0,"wrong origin");
                            test(size(step)<=2,"too many outward neighbors");
                        }
                        int next_k=size(outer);
                        test(next_k<=2*size(Q&T),"expansion");
                        test(next_k<=2*((k-1)/2)&&next_k<k,"decrease");
                        test((next_k+1)/2<(k+1)/2,"round potential");
                        c.sharp+=next_k==2*((k-1)/2)&&next_k>0;
                    }
                }
            }
        }
    }
};
// Optional independent extension through connected cubic graphs on eight
// vertices. Each recursion fills exactly the least unsaturated vertex.
// Higher neighbors are added as an unordered set, so every edge set occurs
// exactly once if all degrees are three.
void cubic8(Graph g, Counts& counts){
    int i=0;
    while(i<g.n && size(g.adj[i])==3)++i;
    if(i==g.n){
        if(g.prepare())g.verify(counts);
        return;
    }
    int need=3-size(g.adj[i]);
    Mask pool=0;
    for(int j=i+1;j<g.n;j++)if(size(g.adj[j])<3)pool|=bit(j);
    if(size(pool)<need)return;
    for(Mask sel=pool;sel;sel=(sel-1)&pool)if(size(sel)==need){
        Graph h=g;
        for(int j=i+1;j<g.n;j++)if(sel&bit(j)){
            h.adj[i]|=bit(j);
            h.adj[j]|=bit(i);
        }
        cubic8(h,counts);
    }
}
int main(int argc,char** argv){
    Counts c;
    if(argc==2 && std::string(argv[1])=="--cubic8"){
        cubic8(Graph(8),c);
        std::cout<<"n=8  connected labelled cubic graphs="<<c.graphs<<'\n';
    }else if(argc!=1){
        std::cerr<<"Usage: check_q63_median [--cubic8]\n";return 2;
    }else for(int n=2;n<=6;n++){
        const auto prev=c.graphs;
        for(Mask edges=0;edges<bit(n*(n-1)/2);edges++){
            Graph g(n);
            int idx=0;
            for(int i=0;i<n;i++)for(int j=i+1;j<n;j++,idx++)if(edges&bit(idx)){
                g.adj[i]|=bit(j);g.adj[j]|=bit(i);
            }
            if(g.prepare())g.verify(c);
        }
        std::cout<<"n="<<n<<"  graphs="<<c.graphs-prev<<'\n';
    }
    std::cout<<"graphs="<<c.graphs<<"  cubic="<<c.cubic<<"  states="<<c.positions
             <<"  probe choices="<<c.actions<<"  answer vectors="<<c.answers
             <<"\nunresolved="<<c.unresolved<<"  hits="<<c.hit
             <<"  possible stays="<<c.stationary<<"  overlapping probes="<<c.coincident
             <<"\nmultiple median choices="<<c.multiple_medians
             <<"  target-probe pairs with ties="<<c.ambiguous_steps
             <<"  median equalities="<<c.equality<<"  positive tight recurrences="<<c.sharp<<'\n';
    test(c.sharp>0&&c.equality>0&&c.ambiguous_steps>0&&c.coincident>0,"case coverage");
    std::cout<<"PASS\n";
}
