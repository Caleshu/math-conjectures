// Independent verification of every hit, including repetitions.
// The first argument is the output catalogue, remaining arguments are raw hit files.
// stdout: file index, row index (both start at 1), class, image of 0,...,n-1.
// stderr: class counts. No input from a graph library is used.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Mask=uint32_t;
constexpr int maxN=30;
using Walks=array<int,10>;
using Key=vector<Walks>;
using Mset=array<Mask,maxN>;
void demand(bool test){if(!test)throw runtime_error("failed verification");}
Mask at(int u){return Mask(1)<<u;}
int remove_one(Mask& bits){int u=countr_zero(bits); bits&=bits-1;return u;}
struct Record{
    int m=0,n=0;
    string tag;
    Mset nb{};
    Key walks;
    Key parse(const string& line){
        istringstream row(line);
        demand(bool(row>>tag>>m>>n));
        demand(1<=n&&n<=maxN&&(m==50||m==51));
        for(int i=0;i<n;i++)demand(bool(row>>nb[i]));
        string more;
        demand(!(row>>more));
        Mask closed[53]{};
        int edges=0;
        for(int i=0;i<n;i++){
            demand(nb[i]&&!(nb[i]&at(i))&&popcount(nb[i])<=4&&(nb[i]>>n)==0);
            for(Mask pending=nb[i];pending;){
                int j=remove_one(pending);
                demand(nb[j]&at(i));
                if(i<j){
                    demand(edges<m);
                    Mask both=nb[i]|nb[j];
                    for(int k=0;k<edges;k++)demand(both&closed[k]);
                    closed[edges++]=both;
                }
            }
        }
        demand(edges==m);
        walks.resize(n);
        for(int i=0;i<n;i++){
            array<int,maxN> p{},q{};
            p[i]=1;
            for(int k=0;k<10;k++){
                for(int u=0;u<n;u++){
                    int s=0;
                    for(Mask v=nb[u];v;)s+=p[remove_one(v)];
                    q[u]=s;
                }
                walks[i][k]=q[i];swap(p,q);
            }
        }
        Key key=walks;
        sort(key.begin(),key.end());return key;
    }
};
struct Match{
    const Record& src;
    const Record& dest;
    int p[maxN]{};
    bool extend(Mask free,const Mset& permitted){
        if(!free)return true;
        int x=-1,best=100;
        for(Mask u=free;u;){
            int y=remove_one(u);
            int cnt=popcount(permitted[y]);
            if(!cnt)return false;
            if(cnt<best){x=y;best=cnt;}
        }
        free^=at(x);
        for(Mask options=permitted[x];options;){
            int z=remove_one(options);
            Mset next=permitted;
            bool ok=true;
            for(Mask pool=free;pool;){
                int y=remove_one(pool);
                next[y]&=src.nb[x]&at(y)?dest.nb[z]:~(dest.nb[z]|at(z));
                if(!next[y]){ok=false;break;}
            }
            p[x]=z;
            if(ok&&extend(free,next))return true;
        }
        return false;
    }
    bool prove(){
        demand(src.n==dest.n && src.m==dest.m);
        Mset permitted{};
        for(int i=0;i<src.n;i++)for(int j=0;j<dest.n;j++)
            if(src.walks[i]==dest.walks[j])permitted[i]|=at(j);
        if(!extend(at(src.n)-1,permitted))return false;
        Mask used=0;
        for(int i=0;i<src.n;i++){
            demand(0<=p[i]&&p[i]<src.n);
            used|=at(p[i]);
            Mask image=0;
            for(Mask y=src.nb[i];y;)image|=at(p[remove_one(y)]);
            demand(image==dest.nb[p[i]]);
        }
        demand(used==at(src.n)-1);return true;
    }
};

// Classify by sorted closed-walk data, refusing to use a match unless
// an actual vertex permutation proves it. Distinct keys imply nonisomorphism.
int main(int argc,char**argv){
    demand(argc>=3);
    map<Key,vector<Record>> catalogue;int total=0;
    string text;
    ofstream refs(argv[1]);demand(bool(refs));
    for(int file=2;file<argc;file++){
        ifstream source(argv[file]);demand(bool(source));
        int count=0;
        map<string,int> classified;
        while(getline(source,text)){
            Record g;Key key=g.parse(text);
            demand(g.tag=="hit");
            auto &group=catalogue[key];int ix=0;
            while(ix<int(group.size())&&!Match{g,group[ix]}.prove())ix++;
            if(ix==int(group.size())){
                g.tag="G"+to_string(10001+total).substr(1);
                group.push_back(g);total++;
                refs<<g.tag<<" "<<g.m<<" "<<g.n;
                for(int v=0;v<g.n;v++)refs<<" "<<g.nb[v];
                refs<<endl;
            }
            const auto& ref=group[ix];
            Match match{g,ref};demand(match.prove());
            classified[ref.tag]++;
            cout<<file-1<<" "<<++count<<" "<<ref.tag;
            for(int j=0;j<g.n;j++)cout<<" "<<match.p[j];
            cout<<'\n';
        }
        demand(source.eof());
        cerr<<file-1<<" "<<count<<" "<<classified.size()<<" "<<total<<" "<<catalogue.size()<<endl;
    }
}
