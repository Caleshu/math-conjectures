// 25-vertex triangle-free quartic graphs with a pair having at least
// three common neighbors. The four-common case is treated separately.
#include "regular.hpp"
struct TripleCommon:Generate{
    int r,w; // w = 1 for a shared off-core parent
    struct Part{M kids,dir,reach,req;int loss;U code;};
    struct Pair{Part a,b;M dir;int loss;U code;};
    struct Multi{Part a,b,c;M dir;int loss;U code;};
    vector<Part> candidates,high,shared;
    vector<Pair> pairs;
    vector<Multi> triples;
    M two=0,three=0,all,incident[14],near[14],far[14],single;
    U guard=0,demand=0;
    U ok=0,upper=0,side=0,joined=0,full=0,hits=0;
    TripleCommon(int rr,int ww,int zz,int ss,int dd,int tt,int qq):
        Generate(zz,ss,dd,tt,qq,3),r(rr),w(ww){ensure(h==12+w);}
    U encode(M set)const{U code=0;for(int x:Bits{set})code|=U(1)<<(4*x);return code;}
    bool fits(U rest,U code)const{return (((rest|guard)-code)&guard)==guard;}
    void one(M set){
        int n=sz(set),lost=3-n;
        M dir=0,reach=0,req=0;
        for(int x:Bits{set}){
            dir|=incident[x];reach|=near[x];
            if(single&bit(x))req|=all^far[x];
        }
        req&=~reach;
        if(lost>r+int(w&&n<=2)||sz(req)>6*lost)return;
        Part item{set,dir,reach,req,lost,encode(set)};
        if(lost<=r){
            candidates.push_back(item);
            if(sz(all^reach)<=6*lost && (w||((dir&two)==two)))high.push_back(item);
        }
        if(w&&n<=2&&sz(req)<=6*(lost-1)){
            --item.loss;shared.push_back(item);
        }
    }
    bool possible(const Part& a,const Part& b)const{
        return sz((all&~(a.reach|b.dir))|a.req)<=6*a.loss;
    }
    void collect(){
        candidates.clear();high.clear();shared.clear();triples.clear();pairs.clear();
        one(0);
        for(int x=z;x<h;x++){
            one(bit(x));
            for(int y=x+1;y<h;y++){
                if((g[x]&bit(y))||sz(g[x]&g[y])>=3)continue;
                one(bit(x)|bit(y));
                for(int v=y+1;v<h;v++){
                    if(((g[x]|g[y])&bit(v))||sz(g[v]&g[x])>=3||sz(g[v]&g[y])>=3)continue;
                    one(bit(x)|bit(y)|bit(v));
                }
            }
        }
        if(high.empty()||(w&&shared.empty()))return;
        for(int i=0;i<int(candidates.size());i++)for(int j=0;j<=i;j++){
            auto a=candidates[i],b=candidates[j];
            if(a.loss+b.loss>2*r||!fits(demand,a.code+b.code)||sz(a.kids&b.kids)>2)continue;
            if(possible(a,b)&&possible(b,a))
                pairs.push_back({a,b,a.dir|b.dir,a.loss+b.loss,a.code+b.code});
        }
        if(w&&!pairs.empty())for(auto c:shared){
            vector<Part> menu;
            for(auto a:candidates)if(a.loss+c.loss<=2*r&&fits(demand,a.code+c.code)&&
                sz(a.kids&c.kids)<=2&&possible(a,c)&&possible(c,a))menu.push_back(a);
            for(int i=0;i<int(menu.size());i++)for(int j=0;j<=i;j++){
                auto a=menu[i],b=menu[j];
                if(a.loss+b.loss+c.loss>2*r||!fits(demand,a.code+b.code+c.code))continue;
                triples.push_back({a,b,c,(a.dir&b.dir)|c.dir,a.loss+b.loss+c.loss,a.code+b.code+c.code});
            }
        }
    }
    void fill(G& f,int i,int first){
        while(i<8-w&&sz(f[h+i])==4){++i;first=i+1;}
        if(i==8-w){
            full++;
            if(f.short_ok(3)&&f.emit())hits++;
            return;
        }
        for(int j=first;j<8-w;j++){
            if(sz(f[h+j])==4||(f[h+i]&f[h+j]))continue;
            f.put(h+i,h+j);fill(f,i,j+1);f.del(h+i,h+j);
        }
    }
    void build(array<M,8> kids){
        joined++;
        // The high vertices 20,21 share 22,23,24. Parents begin at h.
        G f=g;
        for(int i=0;i<3;i++){f.put(20,22+i);f.put(21,22+i);}
        f.put(20,h);f.put(21,h+1);
        if(w){
            f.put(22,h+2);f.put(22,h+4);
            f.put(23,h+3);f.put(23,h+4);
            f.put(24,h+5);f.put(24,h+6);
        }else{
            for(int i=0;i<3;i++){
                f.put(22+i,h+2+2*i);f.put(22+i,h+3+2*i);
            }
        }
        for(int j=0;j<8-w;j++)for(int x:Bits{kids[j]})f.put(h+j,x);
        if(f.short_ok(3))fill(f,0,1);
    }

    void match(){
        if(pairs.empty()||(w&&triples.empty()))return;
        upper++;
        vector<int> eligible;
        for(int i=0;i<int(high.size());i++)for(int j=0;j<=i;j++){
            auto a=high[i],b=high[j];
            if(a.loss+b.loss>2*r||!fits(demand,a.code+b.code))continue;
            if((a.dir^b.dir)&(w?two:three))continue;
            U rest=demand-a.code-b.code;
            M require=all^(a.dir&b.dir);
            eligible.clear();
            for(int k=0;k<int(pairs.size());k++){
                auto &p=pairs[k];
                if((p.dir&require)==require&&fits(rest,p.code))eligible.push_back(k);
            }
            if(eligible.empty())continue;
            side++;
            if(w){
                M mandatory=(two&require)|(three&(a.dir^b.dir));
                for(auto &u:triples)if((u.c.dir&mandatory)==mandatory&&(u.dir&require)==require&&fits(rest,u.code))
                    for(int l:eligible)if(pairs[l].code==rest-u.code){
                        auto &p=pairs[l];
                        build({a.kids,b.kids,u.a.kids,u.b.kids,u.c.kids,p.a.kids,p.b.kids,0});
                    }
            }else{
                sort(eligible.begin(),eligible.end(),[&](int x,int y){
                    return pair{pairs[x].code,x}<pair{pairs[y].code,y};
                });
                for(int x=0;x<int(eligible.size());x++){
                    auto &p=pairs[eligible[x]];
                    for(int y=x;y<int(eligible.size());y++){
                        auto &q=pairs[eligible[y]];
                        if(!fits(rest-p.code,q.code))continue;
                        U target=rest-p.code-q.code;
                        auto at=lower_bound(eligible.begin()+y,eligible.end(),target,
                            [&](int j,U val){return pairs[j].code<val;});
                        for(;at!=eligible.end()&&pairs[*at].code==target;++at){
                            auto &l=pairs[*at];
                            build({a.kids,b.kids,p.a.kids,p.b.kids,q.a.kids,q.b.kids,l.a.kids,l.b.kids});
                        }
                    }
                }
            }
        }
    }
    void handle()override{
        int e=0;two=three=0;
        fill_n(incident,h,0);
        for(int i=0;i<h;i++)for(int j:Bits{g[i]&low(i)}){
            int total=8-degree[i]-degree[j];
            if(total==2)two|=bit(e);
            if(total==3)three|=bit(e);
            incident[i]|=bit(e);incident[j]|=bit(e++);
        }
        ensure(e==12+4*w+r);
        all=low(e);single=low(z+s)^low(z);
        guard=demand=0;
        for(int i=0;i<h;i++){
            guard|=U(8)<<(4*i);demand|=U(4-degree[i])<<(4*i);
            near[i]=far[i]=0;
            for(int x:Bits{bit(i)|g[i]})near[i]|=incident[x];
            for(int x:Bits{g.ball(i)})far[i]|=incident[x];
        }
        ok++;
        collect();match();
    }
};
int main(){
    cerr<<"shared R z s d t q | graphs upper side joined full hits\n";
    for(int w:{0,1})for(int r=0;r<=(w?2:4);r++){
        int h=12+w,b=24-4*w-2*r;
        for(int q=0;q<=h;q++)for(int t=0;t+q<=h;t++)for(int z=0;z+t+q<=h;z++){
            int s=2*h-b-2*z+t+2*q,d=h-z-s-t-q;
            if(min(s,d)<0||4*z>2*d+t)continue;
            if(3*s+4*d+3*t<3*(12+4*w+r)-9-6*w)continue;
            TripleCommon c(r,w,z,s,d,t,q);c.run();
            cerr<<w<<" "<<r<<" "<<z<<" "<<s<<" "<<d<<" "<<t<<" "<<q<<" | "
                <<c.graphs<<" "<<c.upper<<" "<<c.side<<" "<<c.joined<<" "<<c.full<<" "<<c.hits<<endl;
        }
    }
}
