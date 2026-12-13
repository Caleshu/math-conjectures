#ifdef NDEBUG
#error Recompile with assertions enabled
#endif
// Evaluate every interval remaining from check12, using Dyer's path
// formula for R and the original inversion identity for P.
// c++ -std=c++20 -O3 paths.cpp -o paths
// ./paths residual.txt > path-values.txt
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdio>
#include <cstdint>
#include <ctime>
#include <cstdlib>
#include <map>
#include <tuple>
#include <unordered_map>
#include <vector>
using namespace std;
using Word=uint64_t;
using Mask=__uint128_t; // one bit for each of the 66 transpositions
using Poly=array<int,14>;
constexpr int N=12;
int checkedAdd(int a,int b){
    int sum;
    if(__builtin_add_overflow(a,b,&sum))abort();
    return sum;
}
int checkedSub(int a,int b){
    int dif;
    if(__builtin_sub_overflow(a,b,&dif))abort();
    return dif;
}
int entry(Word y,int i){return (y>>(4*i))&15;}
Word parse(const char *p){
    Word y=0;int used=0;
    for(int i=0;i<N;i++){
        int a=p[i]>='a'?p[i]-'a'+10:p[i]-'0';
        assert(0<=a && a<N);
        used|=1<<a;y|=Word(a)<<(4*i);
    }
    assert(used==(1<<N)-1 && p[N]==0);
    return y;
}
int length(Word p){
    int r=0;
    for(int i=0;i<N;++i)for(int j=i+1;j<N;++j)r+=entry(p,i)>entry(p,j);
    return r;
}
struct Vertex{
    Word p;
    int gap;
    size_t offset;
    Mask up;
};
struct Interval{
    bool allowed[1<<N];
    vector<Vertex> points;
    unordered_map<Word,size_t> id;
    vector<size_t> layer[14];
    vector<Poly> partial;
    int top;
    // The permitted prefix sets are determined by sorted-prefix bounds.
    void collect(unsigned used,Word p,int i){
        if(i==N){
            int g=top-length(p);
            assert(g>=0 && g<=13);
            layer[g].push_back(points.size());
            id.emplace(p,points.size());points.push_back({p,g,0,0});
            return;
        }
        for(unsigned z=((1u<<N)-1)^used;z;z&=z-1){
            unsigned m=used|(z&-z);
            if(allowed[m])collect(m,p|(Word(countr_zero(z))<<(4*i)),i+1);
        }
    }
    void prepare(Word x,Word w){
        top=length(w);
        for(unsigned s=0;s<(1u<<N);++s){
            int k=popcount(s);
            int a[N],b[N];
            for(int i=0;i<k;i++){a[i]=entry(x,i);b[i]=entry(w,i);}
            sort(a,a+k); sort(b,b+k);
            unsigned left=s;
            allowed[s]=true;
            for(int i=0;i<k;i++){
                int u=countr_zero(left);left&=left-1;
                if(u<a[i] || u>b[i]){allowed[s]=false;break;}
            }
        }
        collect(0,0,0);
        assert(id.size()==points.size() && id.count(x) && id.count(w));
        assert(layer[0].size()==1);
    }
    Poly compute(Word x,Word w,int d){
        assert(length(w)-length(x)==d && d>0 && d<=13);
        prepare(x,w);
        partial.reserve(9*points.size());
        // Use the reverse of the lexicographic reflection order, so that
        // paths have strictly decreasing lexicographic transposition labels.
        for(int g=0;g<=d;g++)for(size_t j:layer[g]){
            Vertex& y=points[j];
            assert(g<d || y.p==x);
            Poly rhs{};
            y.offset=partial.size();
            partial.push_back(rhs);
            Mask bit=1;
            for(int a=0;a<N;a++)for(int b=a+1;b<N;b++,bit<<=1){
                int va=entry(y.p,a),vb=entry(y.p,b);
                if(va>vb)continue;
                Word h=va^vb;
                Word next=y.p^(h<<(4*a))^(h<<(4*b));
                auto it=id.find(next);
                if(it==id.end())continue;
                const Vertex& z=points[it->second];
                int jump=g-z.gap;
                assert(jump>0 && jump%2==1);
                Mask smaller=z.up&(bit-1);
                int r=popcount(uint64_t(smaller))+popcount(uint64_t(smaller>>64));
                assert(z.offset+r<y.offset);
                // This is P_{z,w} plus contributions with first label
                // smaller than the label of y -> z.
                const Poly& suffix=partial[z.offset+r];
                int shift=jump/2;
                for(int k=0;k<=z.gap;k++){
                    rhs[k+shift]=checkedSub(rhs[k+shift],suffix[k]);
                    rhs[k+shift+1]=checkedAdd(rhs[k+shift+1],suffix[k]);
                }
                y.up|=bit;
                partial.push_back(rhs);
            }
            Poly p{};
            if(!g)p[0]=1;
            else for(int k=0;2*k<g;++k)p[k]=checkedSub(0,rhs[k]);
            assert(p[0]==1);
            for(int k=0;k<=g;++k){
                assert(p[k]>=0);
                assert(checkedSub(p[g-k],p[k])==rhs[k]);
            }
            for(size_t a=y.offset;a<partial.size();a++)
                for(int k=0;k<=(g?((g-1)/2):0);k++)
                    partial[a][k]=checkedAdd(partial[a][k],p[k]);
        }
        return partial[points[id.at(x)].offset];
    }
};
void sample(const char *a,const char *b,int d,Poly expected){
    Interval t;
    auto p=t.compute(parse(a),parse(b),d);
    assert(p==expected);
    fprintf(stderr,"control %s %s: %zu vertices, %zu edges\n",a,b,t.points.size(),t.partial.size()-t.points.size());
}
int main(int argc,char **argv){
    sample("0213456789ab","2301456789ab",3,{1,1});
    sample("0432187659ab","4670891235ab",10,{1,10,29,29,8});
    sample("2106543987ab","5678901234ab",13,{1,10,43,86,84,37,5});
    sample("032187654ba9","3580ab162794",13,{1,10,38,71,70,32,4});
    sample("031287654ba9","3508ab162794",13,{1,9,30,48,38,12,0});
    sample("032187654ba9","3508ab162794",12,{1,8,23,32,22,6});
    if(argc<2)return 0;
    FILE *f=fopen(argv[1],"r");assert(f);
    int d,c,h,rows=0,failures=0;char x[13],w[13];
    map<tuple<int,int,int,int>,int> hist;
    long long vertices=0,edges=0;
    while(fscanf(f,"%d %d %d %12s %12s",&d,&c,&h,x,w)==5){
        Interval t;
        auto p=t.compute(parse(x),parse(w),d);
        ++hist[{d,c,h,p[d/2]}];
        failures+=p[d/2]>4;
        vertices+=t.points.size();edges+=t.partial.size()-t.points.size();
        printf("%d %d %d %s %s",d,c,h,x,w);
        for(int i=0;i<=d/2;i++)printf(" %d",p[i]);
        putchar('\n');
        if(++rows%250==0){
            fflush(stdout);
            fprintf(stderr,"%d rows in %.2fs\n",rows,double(clock())/CLOCKS_PER_SEC);
        }
    }
    assert(feof(f) && !ferror(f));
    for(auto [key,count]:hist){
        auto [gap,cyc,naked,mu]=key;
        fprintf(stderr,"d=%d c=%d h=%d mu=%d count=%d\n",gap,cyc,naked,mu,count);
    }
    fprintf(stderr,"%d rows, %lld vertices, %lld edges, %d failures, %.2f CPU seconds\n",
        rows,vertices,edges,failures,double(clock())/CLOCKS_PER_SEC);
    if(fflush(stdout)!=0 || ferror(stdout) || failures)return 1;
}
