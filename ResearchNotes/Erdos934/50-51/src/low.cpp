// Degree-sum-six search. B is 0..11, A is 12..15, the two ends
// are 16,17. Each remaining vertex is a row of two to four contacts.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <functional>
#include <iostream>
#include <set>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;
using U=uint64_t;
using M=uint64_t;
M bit(int i){return M(1)<<i;}
M low(int n){return bit(n)-1;}
int pop(M m){return popcount(m);}
int take(M& m){int i=countr_zero(m);m&=m-1;return i;}
void check(bool b){if(!b)throw logic_error("low invariant");}
using Pair=pair<int,int>;
using Key=array<Pair,3>;
using Perm=array<int,12>;
struct Stats{
    U labeled=0,bases=0,valid=0,nodes=0,filled=0,hits=0;
};
struct Run{
    int m,cut,r,d;
    vector<Perm> gens;
    vector<Pair> pairs;
    set<Key> seen;
    vector<M> rows[12];
    Stats stats;
    M adj[36]{},need[12]{},links[12]{};
    int cap[12]{},deg[36]{};
    int order=18;
    M active;
    void add(int u,int v){adj[u]|=bit(v);adj[v]|=bit(u);}
    // Fixed edges can get closer via a new row only when each has
    // an endpoint in B with an unfilled place. Test all other pairs.
    bool consistent()const{
        M old=low(order);
        M far[36];
        for(int i=0;i<order;i++){
            M v=adj[i]|bit(i);
            for(M x=adj[i];x;)v|=adj[take(x)];
            if(active&bit(i))v|=active;
            far[i]=old&~v;
        }
        for(int i=0;i<order;i++)for(M s=adj[i]&low(i);s;){
            int j=take(s);
            M bad=far[i]&far[j];
            for(M t=bad;t;)if(adj[take(t)]&bad)return false;
        }
        return true;
    }
    void finish(){
        stats.filled++;
        if(!consistent())return;
        stats.hits++;
        cout<<"hit "<<m<<" "<<order;
        for(int i=0;i<order;i++){check(pop(adj[i])==deg[i]);cout<<" "<<adj[i];}
        cout<<'\n';
    }
    void search(int z=12,int start=0){
        stats.nodes++;
        if(z==12){
            if(!active){finish();return;}
            if(!consistent())return;
            int best=100000;
            for(M q=active;q;){
                int u=take(q),n=0;M possible=0;
                if(pop(need[u])>3*cap[u])return;
                for(M row:rows[u])if(!(row&~active)&&pop(need[u]&~row)<=3*(cap[u]-1)){
                    possible|=row;n++;
                }
                if(n==0||(need[u]&~possible))return;
                // Few possible rows, breaking ties by remaining capacity.
                int cost=n*10+cap[u];
                if(cost<best){best=cost;z=u;}
            }
            check(z<12);
        }
        for(int j=start;j<int(rows[z].size());j++){
            M row=rows[z][j];
            if((row&~active)||pop(need[z]&~row)>3*(cap[z]-1))continue;
            M save[12],old=active;
            check(order<36);
            adj[order]=row;deg[order]=pop(row);
            bool ok=true;
            for(M s=row;s;){
                int u=take(s);
                adj[u]|=bit(order);
                save[u]=need[u];
                need[u]&=~row;
                if(!--cap[u])active^=bit(u);
                if(pop(need[u])>3*cap[u])ok=false;
            }
            for(M s=row;s;)if(need[take(s)]&~active)ok=false;
            order++;
            if(ok){
                if(!cap[z])search();
                else search(z,j);
            }
            order--;
            for(M s=row;s;){
                int u=take(s);
                adj[u]^=bit(order);need[u]=save[u];cap[u]++;
            }
            active=old;
        }
    }
    void prepare(const Key& k){
        fill_n(adj,36,0);fill_n(deg,36,4);
        deg[16]=1+cut;deg[17]=5-cut;
        add(16,17);
        for(int i=0;i<4;i++){
            add(12+i,i<cut?16:17);
            for(int j=3*i;j<3*i+3;j++)add(12+i,j);
        }
        for(int i=0;i<r+d;i++){
            auto [x,y]=k[i];
            if(x==y)deg[x]--;else add(x,y);
        }
        active=0;
        for(int u=0;u<12;u++){
            links[u]=adj[u]&low(12);
            cap[u]=deg[u]-pop(adj[u]);
            if(cap[u]<0||deg[u]<2)return;
            if(cap[u])active|=bit(u);
            for(M s=links[u];s;)if(deg[u]+deg[take(s)]<6)return;
            rows[u].clear();need[u]=0;
        }
        // Comparing the two outer spokes from opposite branches
        // may force their endpoints to occur in a common row.
        for(int u=0;u<cut*3;u++)for(int v=cut*3;v<12;v++){
            if((links[u]&(7u<<(3*(v/3))))||(links[v]&(7u<<(3*(u/3))))||(links[u]&links[v]))continue;
            need[u]|=bit(v);need[v]|=bit(u);
        }
        for(int i=0;i<12;i++)if(pop(need[i])>3*cap[i]||(need[i]&~active))return;
        for(M row=active;row;row=(row-1)&active){
            int size=pop(row);
            if(size<2||size>4)continue;
            bool ok=true;
            for(M s=row;s&&ok;){
                int u=take(s);
                if(size+deg[u]<6){ok=false;break;}
                // Compare this contact with each opposite central spoke.
                for(int j=0;j<4;j++)if((j<cut)!=(u<3*cut))
                    if(!((row|links[u])&(7u<<(3*j))))ok=false;
                if(pop(need[u]&~row)>3*(cap[u]-1))ok=false;
            }
            if(ok)for(M s=row;s;)rows[take(s)].push_back(row);
        }
        stats.valid++;
        search();
    }
    void one(const Key& k){
        stats.labeled++;
        if(!seen.insert(k).second)return;
        vector<Key> stack{k};
        while(!stack.empty()){
            Key a=stack.back();stack.pop_back();
            for(auto &p:gens){
                Key b{{{-1,-1},{-1,-1},{-1,-1}}};
                for(int j=0;j<r+d;j++){
                    auto [x,y]=a[j];b[j]=minmax(p[x],p[y]);
                }
                sort(b.begin(),b.begin()+r+d);
                if(seen.insert(b).second)stack.push_back(b);
            }
        }
        stats.bases++;prepare(k);
    }
    void create(Key k,int depth,int start){
        if(depth==r+d){sort(k.begin(),k.begin()+r+d);one(k);return;}
        if(depth<r){
            for(int j=start;j<int(pairs.size());j++){
                k[depth]=pairs[j];create(k,depth+1,depth+1==r?0:j+1);
            }
        }else{
            for(int j=start;j<12;j++){
                k[depth]={j,j};create(k,depth+1,j);
            }
        }
    }
    void run(){
        Perm p{};for(int j=0;j<12;j++)p[j]=j;
        for(int j=0;j<12;j++){
            for(int k=j+1;k<12;k++)pairs.emplace_back(j,k);
            if(j%3!=2){auto q=p;swap(q[j],q[j+1]);gens.push_back(q);}
        }
        for(int i=1;i<4;i++)if(i!=cut){
            auto q=p;for(int k=0;k<3;k++)swap(q[3*i+k],q[3*i-3+k]);
            gens.push_back(q);
        }
        if(cut==2){auto q=p;for(int k=0;k<6;k++)swap(q[k],q[k+6]);gens.push_back(q);}
        create(Key{{{-1,-1},{-1,-1},{-1,-1}}},0,0);
        check(seen.size()==stats.labeled);
        cerr<<m<<" "<<cut<<" "<<r<<" "<<d<<" | "<<stats.labeled<<" "<<stats.bases<<" "
            <<stats.valid<<" "<<stats.nodes<<" "<<stats.filled<<" "<<stats.hits<<endl;
    }
};
int main(){
    cerr<<"m cut links deficit | labeled orbits retained nodes filled hits\n";
    for(int m:{51,50})for(int c:{1,2})for(int r=0;r<=53-m;r++){
        Run job;job.m=m;job.cut=c;job.r=r;job.d=53-m-r;job.run();
    }
}
