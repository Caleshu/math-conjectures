// Cross-check the regular neighborhood completions by exact cover of
// unordered rows and a separate test of all orientations and residual links.
// Uses the regular outer generator in regular.hpp.
#include "regular.hpp"
#include <unordered_map>
enum Mode { TRI, CYCLE, FOUR, THREE, SHARED };
struct Parent{
    M children,direct,radius,deficit;
};
struct Block{
    M a,b,mask,twice,direct;
    U key;
};
struct Rest{
    array<M,4> cell;
    bool take(M v){
        if(v&~cell[0])return false;
        for(int i=0;i<3;i++)cell[i]=(cell[i]&~v)|(cell[i+1]&v);
        cell[3]&=~v;return true;
    }
    U code()const{return U(cell[0])|(U(cell[1])<<20);}
};
struct Cross:Generate{
    bool paired=false; // two triangles through the root
    Mode mode;
    int links;
    U accepted=0,tests=0,nearly=0,hits=0;
    M single,all,stars[17]{},reach[17]{},beyond[17]{},tight[3]{};
    vector<Parent> parents,high,shared;
    vector<Block> blocks;
    vector<int> pool[18];
    unordered_map<U,vector<int>> final_pairs;
    array<int,4> chosen{};
    M used_high[2]{};
    Rest initial_rest{};
    Cross(Mode mm,int r,int zz,int ss,int dd,int tt,int qq):
        Generate(zz,ss,dd,tt,qq,mm==TRI||mm==FOUR?4:(mm==CYCLE?2:3),mm==TRI),mode(mm),links(r){
        single=low(z+s)^low(z);
        for(int i=0;i<h;i++)for(int j=0;j<4-degree[i];j++)initial_rest.cell[j]|=bit(i);
    }

    // Evaluate every edge against its radius-three line-graph ball
    // by spreading one bit per incident edge twice over the graph.
    void verify(const G& f){
        ++nearly;
        U e[N]{},a[N]{},b[N]{};
        int k=0;
        for(int v=0;v<N;v++){
            ensure(sz(f[v])==4);
            for(int u:Bits{f[v]&low(v)}){
                e[u]|=U(1)<<k;e[v]|=U(1)<<k++;
                if(mode!=TRI&&!paired&&(f[u]&f[v]))return;
            }
            if(mode!=TRI&&!paired)for(int u=0;u<v;u++)if(sz(f[u]&f[v])>common)return;
        }
        ensure(k==50);
        for(int v=0;v<N;v++){
            a[v]=e[v];
            for(int u:Bits{f[v]})a[v]|=e[u];
        }
        for(int v=0;v<N;v++){
            b[v]=a[v];
            for(int u:Bits{f[v]})b[v]|=a[u];
        }
        for(int v=0;v<N;v++)for(int u:Bits{f[v]&low(v)})
            if((b[v]|b[u])!=(U(1)<<50)-1)return;
        hits++;cout<<"hit 50 25";
        for(int v=0;v<N;v++)cout<<" "<<f[v];
        cout<<'\n';
    }
    void complete(G& f,int last,int p=-1,int min_to=0){
        // Fill the parent with greatest residual degree, then choose its
        // remaining neighbors in increasing order.
        if(p<0||sz(f[p])==4){
            p=-1;
            for(int x=h;x<last;x++)if(sz(f[x])<4&&(p<0||sz(f[x])<sz(f[p])))p=x;
            if(p<0){verify(f);return;}
            min_to=h;
        }
        for(int u=min_to;u<last;u++){
            if(p==u||sz(f[u])==4||(f[u]&bit(p))||(f[p]&f[u]))continue;
            f.put(p,u);complete(f,last,p,u+1);f.del(p,u);
        }
    }
    void attach(G& f,int p,M kids){
        for(int x:Bits{kids})f.put(p,x);
    }
    void pack(array<int,4> order,int count){
        tests++;
        G f=g;
        int off=mode==THREE?2:0;
        int core=h+2*count+off;
        if(mode==THREE)core=20;
        if(mode==FOUR)core=paired?20:19;
        if(mode==THREE){
            for(int j=0;j<2;j++){
                attach(f,h+j,used_high[j]);f.put(h+j,20+j);
                for(int i=0;i<3;i++)f.put(20+j,22+i);
            }
        }
        for(int i=0;i<count;i++){
            auto &row=blocks[chosen[order[i]]];
            int k=h+2*i+off,c=core+i+off;
            attach(f,k,row.a);attach(f,k+1,row.b);
            f.put(k,c);f.put(k+1,c);
            if(mode==TRI||mode==CYCLE)f.put(c,core+(i+1)%count);
            else if(mode==FOUR){f.put(c,24);if(!paired)f.put(c,23);else if(i%2)f.put(c,c-1);}
        }
        complete(f,core);
    }
    void orientations(int count){
        if(paired){pack({0,1,2,3},4);pack({0,2,1,3},4);pack({0,3,1,2},4);return;}
        if(mode!=CYCLE){pack({0,1,2,3},count);return;}
        // Every cyclic order modulo reflection and rotation.
        for(int j=1;j<4;j++){
            int k=j==1?2:1,l=6-j-k;
            M a=blocks[chosen[0]].direct&blocks[chosen[j]].direct;
            M b=blocks[chosen[k]].direct&blocks[chosen[l]].direct;
            if((a|b)==all)pack({0,k,j,l},4);
        }
    }
    // Rows omitted on a common edge must be opposite on C4. At most
    // one other chosen row can be opposite any given one.
    bool allowed(int depth,const Block& item)const{
        if(mode!=TRI&&mode!=CYCLE)return true;
        int seen=-1;
        for(int j=0;j<depth;j++)if((blocks[chosen[j]].direct|item.direct)!=all){
            if(mode==TRI||seen>=0)return false;
            seen=j;
        }
        if(seen>=0)for(int j=0;j<depth;j++)if(j!=seen&&
            (blocks[chosen[seen]].direct|blocks[chosen[j]].direct)!=all)return false;
        return true;
    }
    void select(Rest rest,int target,int depth,int floor,M mandatory){
        if(depth==target-1){
            if(rest.cell[2])return;
            auto it=final_pairs.find(rest.code());
            if(it==final_pairs.end())return;
            for(int i:it->second)if(i>=floor){
                auto &b=blocks[i];
                if((mandatory&~b.direct)||!allowed(depth,b))continue;
                chosen[depth]=i;orientations(target);
            }
            return;
        }
        int first_needed=rest.cell[0]?fst(rest.cell[0]):h;
        for(int i:pool[first_needed])if(i>=floor){
            auto &b=blocks[i];
            if((mandatory&~b.direct)||(b.mask&~rest.cell[0])||(b.twice&~rest.cell[1]))continue;
            if(!allowed(depth,b))continue;
            auto left=rest;
            ensure(left.take(b.a)&&left.take(b.b));
            chosen[depth]=i;
            select(left,target,depth+1,i,mandatory);
        }
    }
    void make_child(M m){
        int k=sz(m);
        if(3-k>links+int(mode==SHARED&&k<3))return;
        M direct=0,access=0,must=0;
        for(int v:Bits{m}){
            direct|=stars[v];access|=reach[v];
            if(bit(v)&single)must|=all^beyond[v];
        }
        // This test is only imposed for a saturated parent.
        if(k==3&&(must&~access))return;
        Parent a{m,direct,access,must&~access};
        if(3-k<=links)parents.push_back(a);
        if((mode==THREE||mode==SHARED)&&3-k<=links&&
            (k<3||access==all)&&(mode==SHARED||!(tight[0]&~direct)))high.push_back(a);
        if(mode==SHARED&&k<=2&&2-k<=links)shared.push_back(a);
    }
    bool passes(const Parent& p,const Parent& other,int cap=3)const{
        if(sz(p.children)==cap&&((other.direct|p.radius)!=all||p.deficit))return false;
        return true;
    }
    void create_blocks(){
        blocks.clear();
        final_pairs.clear();
        for(auto& rows:pool)rows.clear();
        for(int j=0;j<int(parents.size());j++)for(int k=0;k<=j;k++){
            auto &a=parents[j],&b=parents[k];
            M both=a.children&b.children,any=a.children|b.children;
            if((both&single)||sz(both)>=common)continue;
            if(6-sz(a.children)-sz(b.children)>links)continue;
            if(!passes(a,b)||!passes(b,a))continue;
            M direct=a.direct|b.direct;
            if(mode==FOUR&&direct!=all)continue;
            if(mode==TRI||mode==CYCLE){
                M x=any&single;
                if(g.next(x)&x)continue;
                if(mode==CYCLE&&g.next(g.next(x)&single)&single&~x)continue;
            }
            blocks.push_back({a.children,b.children,any,both,direct,U(any)|(U(both)<<20)});
        }
        sort(blocks.begin(),blocks.end(),[&](auto &u,auto& v){
            return tuple{u.mask?fst(u.mask):h,u.a,u.b}<tuple{v.mask?fst(v.mask):h,v.a,v.b};
        });
        for(int i=0;i<int(blocks.size());i++){
            auto &b=blocks[i];
            pool[b.mask?fst(b.mask):h].push_back(i);
            final_pairs[b.key].push_back(i);
        }
    }

    void shared_pair(const Parent& A,const Parent& B,Rest left,M must){
        for(auto w:shared){
            auto q=left;
            if(!q.take(w.children))continue;
            M needed=must&~w.direct;
            vector<int> usable;
            for(int j=0;j<int(parents.size());j++){
                auto &u=parents[j];auto trial=q;
                if((needed&~u.direct)||!trial.take(u.children)||!passes(u,w)||!passes(w,u,2))continue;
                usable.push_back(j);
            }
            for(int i=0;i<int(usable.size());i++)for(int j=0;j<=i;j++){
                auto &u=parents[usable[i]],&v=parents[usable[j]];
                auto z=q;
                if(!z.take(u.children)||!z.take(v.children)||z.cell[2])continue;
                auto it=final_pairs.find(z.code());if(it==final_pairs.end())continue;
                for(int l:it->second){
                    auto &b=blocks[l];
                    if(must&~b.direct)continue;
                    tests++;
                    G f=g;
                    for(int x:{20,21})for(int y:{22,23,24})f.put(x,y);
                    f.put(13,20);f.put(14,21);f.put(15,22);f.put(16,23);f.put(17,22);
                    f.put(17,23);f.put(18,24);f.put(19,24);
                    attach(f,13,A.children);attach(f,14,B.children);
                    attach(f,15,u.children);attach(f,16,v.children);attach(f,17,w.children);
                    attach(f,18,b.a);attach(f,19,b.b);
                    complete(f,20);
                }
            }
        }
    }
    void handle()override{
        all=0;int id=0;fill_n(stars,h,0);fill_n(tight,3,0);
        for(int i=0;i<h;i++)for(int j:Bits{g[i]&low(i)}){
            int sum=8-degree[i]-degree[j];
            if(sum>=2&&sum<=4)tight[sum-2]|=bit(id);
            stars[i]|=bit(id);stars[j]|=bit(id++);
        }
        int base_edges=mode==TRI?23:(mode==FOUR?(paired?12:10):(mode==CYCLE?14:(mode==THREE?12:16)));
        ensure(id==base_edges+links);
        all=low(id);
        for(int x=0;x<h;x++){
            reach[x]=beyond[x]=stars[x];
            for(int y:Bits{g[x]})reach[x]|=stars[y];
            for(int y:Bits{g.next(g[x])|g[x]})beyond[x]|=stars[y];
        }
        parents.clear();high.clear();shared.clear();
        make_child(0);
        for(int a=z;a<h;a++){
            make_child(bit(a));
            for(int b=z;b<a;b++){
                M m=bit(a)|bit(b);
                if(mode!=TRI&&(g[a]&bit(b)))continue;
                if(mode==TRI&&((g[a]&bit(b))&&(m&single)==m))continue;
                make_child(m);
                for(int c=z;c<b;c++){
                    if(g[c]&m){
                        if(mode!=TRI)continue;
                        if((bit(c)&single)&&(g[c]&m&single))continue;
                    }
                    make_child(m|bit(c));
                }
            }
        }
        if((mode==THREE||mode==SHARED)&&high.empty())return;
        create_blocks();if(blocks.empty())return;
        accepted++;
        if(mode==TRI||mode==CYCLE||mode==FOUR){
            select(initial_rest,mode==TRI?3:4,0,0,0);
            return;
        }
        for(int u=0;u<int(high.size());u++)for(int v=0;v<=u;v++){
            auto a=high[u],b=high[v];
            if((a.direct^b.direct)&tight[mode==THREE?1:0])continue;
            auto left=initial_rest;
            if(!left.take(a.children)||!left.take(b.children))continue;
            used_high[0]=a.children;used_high[1]=b.children;
            M need=all^(a.direct&b.direct);
            if(mode==THREE)select(left,3,0,0,need);
            else shared_pair(a,b,left,need);
        }
    }
    void process(){
        run();
        cerr<<mode<<" "<<links<<" "<<z<<" "<<s<<" "<<d<<" "<<t<<" "<<q<<" | "
            <<graphs<<" "<<accepted<<" "<<tests<<" "<<nearly<<" "<<hits<<endl;
    }
};
int main(int argc,char** argv){
    int restrict_to=argc>=2?atoi(argv[1]):-1;
    cerr<<"mode links z s d t q | graphs accepted tests completed hits\n";
    if(restrict_to<0||restrict_to==TRI){
        Cross(TRI,0,0,14,2,0,0).process();
        Cross(TRI,0,0,15,0,1,0).process();
        Cross(TRI,0,2,10,4,0,0).process();
        Cross(TRI,1,0,16,0,0,0).process();
    }
    if(restrict_to<0||restrict_to==FOUR){
        Cross(FOUR,0,0,0,10,0,1).process();
        Cross(FOUR,0,0,0,9,2,0).process();
        Cross(FOUR,0,0,1,7,3,0).process();
        Cross bow(FOUR,0,0,0,12,0,0);bow.paired=true;bow.process();
    }
    for(auto c:{CYCLE,THREE,SHARED})if(restrict_to<0||restrict_to==c){
        int n=c==THREE?12:13;
        for(int r=0;r<=(c==CYCLE?5:(c==THREE?4:2));r++){
            for(int z=0;z<=n;z++)for(int s=0;s+z<=n;s++)for(int d=0;d+s+z<=n;d++){
                int contacts=(c==SHARED?20:24)-2*r;
                int t=4*n-4*z-3*s-2*d-contacts;
                int q=n-z-s-d-t;
                if(min(t,q)<0||4*z>2*d+t)continue;
                ensure(s+2*d+3*t+4*q==contacts);
                int supply=3*s+4*d+3*t;
                if(c==CYCLE){
                    if(supply<2*(14+r))continue;
                }else if(supply<3*(12+4*(c==SHARED)+r)-9-6*(c==SHARED))continue;
                Cross(c,r,z,s,d,t,q).process();
            }
        }
    }
}
