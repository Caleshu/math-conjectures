#include <unordered_map>
#include "regular.hpp"
struct Square:Generate{
    int r;
    U good=0;
    Square(int rr,int zz,int ss,int dd,int tt,int qq):Generate(zz,ss,dd,tt,qq,2),r(rr){}

    struct Children{M kids,direct,near,unmet;};
    struct Row{M a,b,used,direct;U code;};
    vector<Children> children[4];
    vector<Row> rows[7];
    M all,incident[14],near[14],far[14],singles,zero;
    U encode(M a)const{U c=0;for(int x:Bits{a})c|=U(1)<<(3*x);return c;}
    void child(M k){
        int cap=sz(k);
        if(3-cap>r)return;
        M direct=0,reach=0,demand=0;
        for(int x:Bits{k}){
            direct|=incident[x];reach|=near[x];
            if(singles&bit(x))demand|=all^far[x];
        }
        demand&=~reach;
        if(sz(demand)>6*(3-cap))return;
        children[cap].push_back({k,direct,reach,demand});
    }
    void build(){
        zero=low(z);singles=low(z+s)^zero;
        for(auto &v:children)v.clear();
        for(auto &v:rows)v.clear();
        fill_n(incident,h,0);
        int e=0;
        for(int x=0;x<h;x++)for(int y:Bits{g[x]&low(x)}){
            incident[x]|=bit(e);incident[y]|=bit(e++);
        }
        ensure(e==14+r);all=low(e);
        for(int x=0;x<h;x++){
            near[x]=far[x]=0;
            for(int u:Bits{bit(x)|g[x]})near[x]|=incident[u];
            for(int u:Bits{g.ball(x)})far[x]|=incident[u];
        }
        child(0);
        for(int i=z;i<h;i++){
            child(bit(i));
            for(int j=i+1;j<h;j++){
                if((g[i]&bit(j))||sz(g[i]&g[j])>=2)continue;
                child(bit(i)|bit(j));
                for(int k=j+1;k<h;k++){
                    if(((g[i]|g[j])&bit(k))||sz(g[i]&g[k])>=2||sz(g[j]&g[k])>=2)continue;
                    child(bit(i)|bit(j)|bit(k));
                }
            }
        }
        for(int i=3;i>=0;i--)for(int j=i;j>=0;j--){
            int missed=6-i-j;
            if(missed>r)continue;
            for(auto a:children[i])for(auto b:children[j]){
                if(i==j && a.kids>b.kids)continue;
                M overlap=a.kids&b.kids;
                if((overlap&singles)||sz(overlap)>1)continue;
                M pa=a.unmet|(all&~(a.near|b.direct)),pb=b.unmet|(all&~(b.near|a.direct));
                if(sz(pa)>6*(3-i)||sz(pb)>6*(3-j))continue;
                M used=a.kids|b.kids,one=used&singles,opposite=g.next(one)&singles;
                if((opposite&one)||(g.next(opposite)&singles&~one)||sz(opposite)>6)continue;
                M direct=a.direct|b.direct;
                rows[missed].push_back({a.kids,b.kids,used,direct,encode(a.kids)+encode(b.kids)});
            }
        }
    }

    U pairs=0,quad=0,linked=0,hits=0;
    M kids[8],direct[8],reach[8];
    void internal(G &f,int p,int start,array<M,8> need){
        while(p<8 && sz(f[13+p])==4){
            if(need[p])return;
            p++;start=p+1;
        }
        if(p==8){
            linked++;
            if(f.short_ok(2)&&f.emit())hits++;
            return;
        }
        for(int j=start;j<8;j++){
            if(sz(f[13+j])==4||(f[13+p]&f[13+j]))continue;
            auto next=need;
            next[p]&=~direct[j];next[j]&=~direct[p];
            if((next[p]&&sz(f[13+p])==3)||(next[j]&&sz(f[13+j])==3))continue;
            f.put(13+p,13+j);
            internal(f,p,j+1,next);
            f.del(13+p,13+j);
        }
    }
    void finish_rows(array<const Row*,4> pick){
        ++quad;
        M extra[14]{};
        for(int i=0;i<4;i++){
            kids[2*i]=pick[i]->a;kids[2*i+1]=pick[i]->b;
            for(int j=2*i;j<=2*i+1;j++){
                direct[j]=reach[j]=0;
                for(int x:Bits{kids[j]}){
                    direct[j]|=incident[x];reach[j]|=near[x];
                }
                for(int x:Bits{kids[j]})extra[x]|=direct[j];
            }
        }
        array<M,8> req{};
        for(int j=0;j<8;j++){
            req[j]=all&~(reach[j]|direct[j^1]);
            for(int x:Bits{kids[j]})req[j]|=all&~(reach[j]|far[x]|extra[x]);
            if(sz(req[j])>6*(3-sz(kids[j])))return;
        }
        G graph=g;
        for(int i=0;i<4;i++){
            graph.put(21+i,21+(i+1)%4);
            for(int j=2*i;j<=2*i+1;j++){
                graph.put(21+i,13+j);
                for(int x:Bits{kids[j]})graph.put(13+j,x);
            }
        }
        if(!graph.short_ok(2))return;
        internal(graph,0,1,req);
    }
    struct Duo{int first,second;};
    // Generate two adjacent pairs. Three bits per outer vertex hold
    // the contact totals. No subtraction is used until underflow is ruled out.
    void combine(){
        vector<const Row*> list;
        for(auto& pool:rows)for(auto& item:pool)list.push_back(&item);
        U goal=0;
        for(int x=0;x<13;x++){
            goal|=U(4-degree[x])<<(3*x);
        }
        unordered_map<U,vector<Duo>> joins;
        for(int i=0;i<int(list.size());i++){
            auto a=list[i];
            for(int j=i;j<int(list.size());j++){
                auto b=list[j];
                if((a->direct|b->direct)!=all)continue;
                if(a->used&b->used&singles)continue;
                U sum=a->code+b->code;
                // Test that the pair does not overspend any contact count.
                bool accept=true;
                for(int x:Bits{a->used&b->used}){
                    if(int((sum>>(3*x))&7)>4-degree[x]){accept=false;break;}
                }
                if(!accept)continue;
                pairs++;
                joins[sum].push_back({i,j});
                auto found=joins.find(goal-sum);
                if(found==joins.end())continue;
                for(auto [u,v]:found->second){
                    auto c=list[u],d=list[v];
                    if((b->direct|c->direct)==all&&(a->direct|d->direct)==all)
                        finish_rows({a,b,c,d});
                    if(i!=j&&u!=v&&(b->direct|d->direct)==all&&(a->direct|c->direct)==all)
                        finish_rows({a,b,d,c});
                }
            }
        }
    }

    void handle()override{
        M S=low(z+s)^low(z);
        int zed[14]{};
        for(int x:Bits{S})if(!zed[x]){
            zed[x]=1;M pending=bit(x);
            while(pending){
                int i=get(pending);
                for(int y:Bits{g[i]&S}){
                    if(zed[y]==zed[i])return;
                    if(!zed[y]){zed[y]=-zed[i];pending|=bit(y);}
                }
            }
        }
        good++;build();combine();
    }
};
int main(int argc,char**argv){
    for(int r=0;r<=5;r++)if(argc<2||atoi(argv[1])==r){
        U graphs=0,allow=0;
        for(int q=0;q<=13;q++)for(int t=0;t<=13;t++){
            if(2*r+t+3*q>11)continue;
            for(int z=0;z<=13;z++){
                int s=2+2*r-2*z+t+2*q,d=13-z-s-t-q;
                if(min(s,d)<0||4*z>2*d+t||2*r+t+3*q+z>11)continue;
                Square c(r,z,s,d,t,q);c.run();
                graphs+=c.graphs;allow+=c.good;
                cerr<<r<<" "<<z<<" "<<s<<" "<<d<<" "<<t<<" "<<q<<" | "<<c.graphs<<" "<<c.good<<" "<<c.pairs<<" "<<c.quad<<" "<<c.linked<<" "<<c.hits<<endl;
            }
        }
        cerr<<"total "<<r<<" "<<graphs<<" "<<allow<<endl;
    }
}
