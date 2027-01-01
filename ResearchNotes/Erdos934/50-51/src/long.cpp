// Quartic graphs of order 25, girth at least five.
#include "regular.hpp"
using Four=array<int,4>;
using Partition=array<M,3>;
struct High:Generate{
    int r;
    M cover[9]{},support[4]{};
    G base;
    Four demand{};
    vector<Partition> lists[4];
    U labels=0,cases=0,live=0,menus=0,depth[4]{},hits=0;
    High(int a,int b,int c,int d):
        Generate(0,a,b,c,d,1),r(2+(3*a+2*b+c)/2){ensure(h==8);}
    // 0..7 outer, root=8, A=9..12, parent groups=13..24
    static int p(int i,int k=0){return 13+3*i+k;}
    static M group(int i){return M(7)<<p(i);}
    bool allowing(int i,int j)override{return degree[i]+degree[j]<=4;}

    // Quotient labeled outer components by reversal and permutation of
    // components, and try every simultaneous permutation of the four branches.
    set<vector<U>> done;
    vector<U> signature(Four p)const{
        M label[9]{};
        for(int x=0;x<8;x++)for(int i:Bits{cover[x]})label[x]|=bit(p[i]);
        M pool=low(8);
        vector<U> key;
        while(pool){
            M C=bit(fst(pool));
            while(g.next(C)&~C)C|=g.next(C);
            pool^=C;
            M leaves=0,center=0;
            for(int x:Bits{C}){
                if(degree[x]==1)leaves|=bit(x);
                if(degree[x]==3)center|=bit(x);
            }
            if(sz(C)==1)key.push_back(1);
            else if(center){
                ensure(sz(center)==1&&sz(leaves)==3&&sz(C)==4);
                key.push_back(16+label[fst(center)]);
            }else if(!leaves){
                int x=fst(C);
                key.push_back(256+16*sz(C)+min(label[x],15^label[x]));
            }else{
                ensure(sz(leaves)==2);
                U best=~U(0);
                for(int x:Bits{leaves}){
                    M rest=C;U path=4096+sz(C);
                    while(true){
                        path=(path<<4)|label[x];rest^=bit(x);
                        if(!rest)break;
                        ensure(sz(g[x]&rest)==1);
                        x=fst(g[x]&rest);
                    }
                    best=min(best,path);
                }
                key.push_back(best);
            }
        }
        sort(key.begin(),key.end());return key;
    }
    bool fresh(){
        Four perm{0,1,2,3};auto key=signature(perm);
        while(next_permutation(perm.begin(),perm.end()))key=min(key,signature(perm));
        return done.insert(key).second;
    }
    bool maximum(const G& f)const{
        for(int x=0;x<N;x++){
            M b=f.next(f[x])&~bit(x);int twice=0;
            for(int y:Bits{b})twice+=sz(f[y]&b);
            if(twice>2*r)return false;
        }
        return true;
    }

    bool possible(const G& f,int completed)const{
        if(!f.short_ok(1))return false;
        G over=f;
        for(int i=0;i<4;i++)if(!(completed&bit(i))){
            for(int b:Bits{group(i)})if(sz(f[b])<4){
                M seen=f.ball(b);
                M allowed=support[i]&~(seen|f.next(seen));
                if(sz(allowed)+sz(f[b])<4)return false;
                over.a[b]|=allowed;
                for(int x:Bits{allowed})over.a[x]|=bit(b);
            }
        }
        for(int x=0;x<8;x++)if(sz(over[x])<4)return false;
        return f.distance(over);
    }
    G attach(G f,int i,Partition a)const{
        for(int j=0;j<3;j++)for(int x:Bits{a[j]})f.put(p(i,j),x);
        return f;
    }
    void branches(int i,int k,M left,Partition a){
        if(k==3){
            ensure(!left);
            if(possible(attach(base,i,a),bit(i)))lists[i].push_back(a);
            return;
        }
        int capacity=4-sz(base[p(i,k)]);
        bool twin=k&&capacity==3&&sz(base[p(i,k-1)])==1;
        for(M u=left;;u=(u-1)&left){
            if(sz(u)==capacity&&(!twin||a[k-1]<u)){
                a[k]=u;
                branches(i,k+1,left^u,a);
            }
            if(!u)break;
        }
    }
    void match(const G& f,Four order,int k,int active){
        int j=order[k];
        for(auto &item:lists[j]){
            G next=attach(f,j,item);
            if(k&&!possible(next,active|bit(j)))continue;
            if(k==3&&!maximum(next))continue;
            depth[k]++;
            if(k==3){ensure(next.emit());hits++;}
            else match(next,order,k+1,active|bit(j));
        }
    }
    void split_all(){
        ++cases;
        if(!possible(base,0))return;
        ++live;
        Four ids{0,1,2,3};
        // Try branches with fewest potential subdivisions first.
        sort(ids.begin(),ids.end(),[&](int i,int j){return pair{sz(support[i]),i}<pair{sz(support[j]),j};});
        for(int i:ids){
            lists[i].clear();branches(i,0,support[i],Partition{});
            if(lists[i].empty())return;
        }
        menus++;
        sort(ids.begin(),ids.end(),[&](int i,int j){return pair{lists[i].size(),i}<pair{lists[j].size(),j};});
        match(base,ids,0,0);
    }
    // Group-pair indices increase. Within a pair the edges are a matching
    // ordered by their first endpoint. Previously unseen parents are named
    // on first appearance.
    void link(Four rest,Four named,int last,int bound){
        int i=0;
        while(i<4&&!rest[i])i++;
        if(i==4){split_all();return;}
        for(int j=i+1;j<4;j++)if(rest[j]&&4*i+j>=last){
            int key=4*i+j;
            int start=key==last?bound:0;
            for(int u=start;u<3&&u<=named[i];u++){
                int a=p(i,u);
                if(base[a]&group(j))continue;
                M two=base.ball(a),three=base.next(two);
                for(int v=0;v<3&&v<=named[j];v++){
                    int b=p(j,v);
                    if((base[b]&group(i))||((two|three)&bit(b)))continue;
                    auto l=rest,k=named;
                    l[i]--;l[j]--;
                    k[i]=max(k[i],u+1);k[j]=max(k[j],v+1);
                    base.put(a,b);
                    link(l,k,key,u+1);
                    base.del(a,b);
                }
            }
        }
    }
    void paint(int x){
        if(x==8){
            for(int i=0;i<4;i++){
                int u=9-sz(support[i]),extra=0;
                for(int v:Bits{support[i]})extra+=sz(g[v]&support[i]&low(v));
                if(u+extra>r)return;
                demand[i]=u;
            }
            if(!fresh())return;
            labels++;
            base=g;
            for(int i=0;i<4;i++){
                base.put(8,9+i);
                for(int k=0;k<3;k++)base.put(9+i,p(i,k));
            }
            link(demand,Four{},0,0);return;
        }
        M must=0;
        for(int y:Bits{g[x]&low(x)})must|=15^cover[y];
        for(M s=1;s<=15;s++)if(sz(s)==4-degree[x] && (s&must)==must){
            bool ok=true;
            for(int i=1;i<4;i++)
                if(support[i]==support[i-1]&&(s&bit(i))&&!(s&bit(i-1)))ok=false;
            if(!ok)continue;
            cover[x]=s;
            for(int j:Bits{s})support[j]|=bit(x);
            paint(x+1);
            for(int j:Bits{s})support[j]&=~bit(x);
        }
    }
    void handle()override{paint(0);}
    void report(){
        cerr<<r<<" "<<s<<" "<<d<<" "<<t<<" "<<q<<" | "<<graphs<<" "<<labels<<" "
            <<cases<<" "<<live<<" "<<menus;
        for(auto c:depth)cerr<<" "<<c;
        cerr<<" "<<hits<<endl;
    }
};
int main(int argc,char** argv){
    cerr<<"r degree3 degree2 degree1 degree0 | outer labels bases live lists one two three four hits\n";
    for(int r=2;r<=10;r++)if(argc<2||r==atoi(argv[1])){
        for(int a=0;a<=2;a++)for(int b=0;b<=8-a;b++){
            int c=2*(r-2)-3*a-2*b,d=8-a-b-c;
            if(c<3*a||d<0)continue;
            High search(a,b,c,d);search.run();search.report();
        }
    }
}
