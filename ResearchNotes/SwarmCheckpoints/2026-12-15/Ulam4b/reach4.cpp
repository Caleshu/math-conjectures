// Exploratory local entailment search. Excludes no global case by itself.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
#include <set>
#include <string>
#include <cadical.hpp>
using namespace std;
struct Pt {
    int k,z,t;
    Pt operator+(Pt x)const{return {k+x.k,z+x.z,t+x.t};}
    Pt operator-(Pt x)const{return {k-x.k,z-x.z,t-x.t};}
    Pt operator*(int i)const{return {i*k,i*z,i*t};}
    bool operator<(Pt x)const{return tie(k,z,t)<tie(x.k,x.z,x.t);}
    bool operator==(Pt x)const{return k==x.k&&z==x.z&&t==x.t;}
};
Pt O{0,0,0},X{0,-1,1},Y{0,0,1},Z{0,1,1},T{1,0,1},J{0,1,0},K{1,0,0};
vector<Pt>D={X,Y,Z,T};
long pos(Pt x){return 1000000L*x.k+1000L*(x.z+x.t-x.k)+2*(x.t-x.k);}

struct Solver{
    CaDiCaL::Solver c;
    int n=0;
    int add(){return ++n;}
    void cl(const vector<int>& x){for(int a:x)c.add(a);c.add(0);}
    int conj(const vector<int>& x){
        int v=add(); vector<int>a{v};
        for(int t:x){cl({-v,t});a.push_back(-t);}
        cl(a); return v;
    }
    void exact(int y,vector<int>& x){
        vector<int>w=x;w.push_back(-y);cl(w);
        for(int i=0;i<x.size();i++){
            for(int j=0;j<i;j++)cl({-y,-x[i],-x[j]});
            w=x;w.push_back(y);w[i]=-w[i];cl(w);
        }
    }
};

struct Language {
    vector<Pt> w;
    vector<uint8_t> ok;
    int n=1;
    Language(const vector<Pt>&v):w(v){
        for(auto q:w)n*=3; ok.resize(n);
        for(int i=0;i<n;i++){
            bool a=false,b=false;
            for(int j=i;j;j/=3){a|=j%3==1;b|=j%3==2;}
            ok[i]=!a||!b;
        }
    }
};
int A=2,W=7,R=4,B=0,mode=0,H=1,cut=0;
int bound=3000;
int prior(Pt q){return mode==0?q.t:mode==1?pos({q.k,q.z,q.t+(1-A)*q.k}):mode==2?q.t*2+q.k:mode==3?(q.t+q.z+q.k)*1000+q.t:mode==4?q.k:q.t*1000+q.z;}
vector<Language>l;
typedef vector<array<int,2>> Word;
struct Field:Solver{
    map<Pt,array<int,2>> m;
    int one;
    Word word(const Language &u,Pt g){
        Word w;
        for(Pt v:u.w){
            if(!m.count(v+g))return {};
            w.push_back(m.at(v+g));
        }
        return w;
    }
    int gate(const Language& a,const Word& w,int depth,int i,int k,vector<map<array<int,3>,int>>&cache){
        if(depth==w.size())return a.ok[i]?one:-one;
        array<int,3> e;
        for(int j=0;j<3;j++)e[j]=gate(a,w,depth+1,i+j*k,k*3,cache);
        if(e[0]==e[1]&&e[1]==e[2])return e[0];
        if(cache[depth].count(e))return cache[depth][e];
        int y=add(),u=w[depth][0],v=w[depth][1];
        for(int t:{-1,1}){
            if(e[0]*t!=one)cl({-t*y,u,v,t*e[0]});
            if(e[1]*t!=one)cl({-t*y,-u,t*e[1]});
            if(e[2]*t!=one)cl({-t*y,-v,t*e[2]});
        }
        return cache[depth][e]=y;
    }
    int pass(const Language& a,const Word&w){
        vector<map<array<int,3>,int>>cache(w.size());
        return gate(a,w,0,0,1,cache);
    }
    Field(bool test=false){
        c.set("quiet",1); c.configure("plain");one=add();cl({one});
        for(int k=-B;k<=B;k++)for(int z=-W;z<=W;z++)for(int t=-R;t<=R;t++)m[{k,z,t}]={add(),add()};
        for(auto [q,b]:m){
            if(test&&q==O){cl({b[0]});cl({b[1]});}
            else cl({-b[0],-b[1]});
            for(int j=0;j<=1;j++){
                vector<int>v;
                for(auto d:D)if(m.count(q+d*(2*j-1)))v.push_back(m.at(q+d*(2*j-1))[j]);
                if(v.size()==D.size())exact(b[j],v);
                else for(int k=1;k<v.size();k++)for(int r=0;r<k;r++)cl({-b[j],-v[k],-v[r]});
            }
            if(prior(q)>=(test?-cut:0))continue;
            if(H&&prior(q)<-H)continue;
            for(const auto &a:l){
                auto w=word(a,q);
                if(w.empty())continue;
                bool over=false;if(test)for(auto v:a.w)if(q+v==O)over=true;
                if(!over)cl({pass(a,w)});
            }
        }
    }
    int solve(){c.limit("conflicts",bound);return c.solve();}
    int find(){
        vector<Word> w;
        vector<int> left;
        for(auto &a:l){w.push_back(word(a,O));assert(!w.back().empty());int q=add();cl({-q,-pass(a,w.back())});left.push_back(q);}
        cl(left);
        int cnt=0,r;
        while((r=solve())==10){
            vector<vector<int>> prohib;
            for(int j=0;j<l.size();j++){
                int i=0,k=1;vector<int> block;
                for(auto [x,y]:w[j]){
                    int a=c.val(x)>0?1:c.val(y)>0?2:0;
                    i+=k*a;k*=3;
                    if(a)block.push_back(a==1?-x:-y);else{block.push_back(x);block.push_back(y);}
                }
                if(!l[j].ok[i]){l[j].ok[i]=1;cnt++;block.push_back(-left[j]);prohib.push_back(block);}
            }
            if(prohib.empty()){cerr<<"no change!"<<endl;exit(1);}
            for(auto &v:prohib)cl(v);
        }
        if(r!=20)return -cnt-1;
        return cnt;
    }
};
int main(int argc,char**argv){
    int L=atoi(argv[1]);W=atoi(argv[2]);R=atoi(argv[3]);B=atoi(argv[4]);mode=atoi(argv[5]);H=atoi(argv[6]);
    if(argc>10)A=atoi(argv[10]);D.back()=T={1,0,A};
    if(B==0)D.pop_back();int shape=argc>7?atoi(argv[7]):0;
    if(argc>8)bound=atoi(argv[8]);
    if(argc>9)cut=atoi(argv[9]);
    if(shape&512){for(int i=0;i<3;i++){Pt q=K+Y*(-i);l.emplace_back(vector<Pt>{O,J,O-J,q,q+J,q-J});}}
    if(shape&1024){for(int a=0;a<2;a++)for(int j:{1,-1}){Pt q=J*j;l.emplace_back(vector<Pt>{O,q,Y,Y+q,K-Y*a,K-Y*a+q});}}
    if(shape&2048){for(int j:{1,-1}){Pt q=J*j;l.emplace_back(vector<Pt>{O,q,Y,Y+q,K,K+q,K-Y,K-Y+q});}}
    if(shape&4096){for(int i:{1,-1})for(auto d:D){l.emplace_back(vector<Pt>{O,X*i,Y*i,Z*i,T*i,d*i+J,d*i-J});}}
    if(shape&256){for(auto x:D){vector<Pt>w={O};for(auto d:D)w.push_back(d);for(auto d:D)if(!(x==d))w.push_back(x-d);l.emplace_back(w);}}
    if(!shape||shape&1){vector<Pt>w;for(int i=0;i<L;i++)w.push_back(J*(i-L/2));l.emplace_back(w);}
    if(shape&2)for(int v:{1,-1}){vector<Pt>w;for(int i=0;i<L;i++)w.push_back(J*(i-L/2)+K*(i%2*v));l.emplace_back(w);}
    if(shape&4){vector<Pt>w;for(int i=0;i<L;i++)w.push_back(J*(i/2-L/4)+K*(i%2));l.emplace_back(w);}
    if(shape&8){vector<Pt>w;for(int i=0;i<L;i++)w.push_back(J*(i/2-L/4)+Y*(i%2));l.emplace_back(w);}
    if(shape&16){for(int v:{1,-1}){vector<Pt>w;for(int i=0;i<L;i++)w.push_back(J*(i%3-1)+K*(i/3*v));l.emplace_back(w);}}
    if(shape&32){for(int v:{1,-1}){vector<Pt>w;for(int i=0;i<L;i++)w.push_back(J*(i-L/2)+K*(v*(i==L/2)));l.emplace_back(w);}}
    if(shape&64){for(int v:{1,-1}){vector<Pt>w;for(int i=0;i<L;i++)w.push_back(J*(i-L/2)+Y*(v*(i==L/2)));l.emplace_back(w);}}
    if(shape&128){l.emplace_back(vector<Pt>{X,Y,Z,T,O});l.emplace_back(vector<Pt>{O-X,O-Y,O-Z,O-T,O});}
    for(int it=0;it<30;it++){
        Field s;int n=s.find();Field t(true);int a=t.solve();
        cout<<it<<" add "<<n<<" hit "<<a<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
        if(double(clock())/CLOCKS_PER_SEC>15||n<=0||a==10){if(a==10&&argc>11)for(int j=-R;j<=R;j++){for(int k=-B;k<=B;k++){for(int z=-W;z<=W;z++){auto u=t.m.at({k,z,j});cout<<".ABX"[(t.c.val(u[0])>0)+2*(t.c.val(u[1])>0)];}cout<<' ';}cout<<endl;}break;}
    }
}
