#ifdef NDEBUG
#error Recompile with assertions enabled
#endif
// Independent fixed-degree check. This program never deletes a position.
// Build: c++ -O3 -std=c++20 check12.cpp -o check12
// Run: ./check12 residual.txt clean.txt > fixed-census.txt
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <numeric>
#include <vector>
using namespace std;
using Int=long long;
static_assert(sizeof(unsigned)==4);
constexpr int N=12;
constexpr unsigned masks=1u<<(2*N-2);
using Word=array<unsigned char,N>;
int rankLength(const Word& a){
    int r=0;
    for(int i=0;i<N;i++)for(int j=0;j<i;j++)r+=(a[j]>a[i]);
    return r;
}
Word inverseOf(const Word& a){
    Word b;
    for(int i=0;i<N;i++)b[a[i]]=i;
    return b;
}
Word flip(Word a){for(auto& z:a)z=N-1-z;return a;}
Word turn(Word a){reverse(a.begin(),a.end());return flip(a);}
bool canonical(const Word& a,const Word& b){return a<=b && a<=turn(a) && a<=turn(b);}
unsigned required(const Word& a){
    unsigned r=0;
    for(int i=0;i<N-1;i++){
        if(a[i]>a[i+1] || (i>0 && a[i-1]>a[i+1]) || (i<N-2 && a[i]>a[i+2]))r|=1u<<i;
    }
    return r;
}
unsigned actual(const Word& a){
    unsigned r=0;
    for(int i=0;i<N-1;i++)r|=unsigned(a[i]>a[i+1])<<i;
    return r;
}
unsigned both(const Word& a){return (actual(a)<<(N-1))|actual(inverseOf(a));}
int cost[1<<(N-1)];
// Compare the sorted members of two subsets with equal cardinality.
unsigned char dominates[1<<N][1<<N];
void initialize(){
    dominates[0][0]=1;
    for(unsigned x=1;x<(1u<<N);x++)
        for(unsigned y=1;y<(1u<<N);y++)
            dominates[x][y]=countr_zero(x)<=countr_zero(y) && dominates[x&(x-1)][y&(y-1)];
    for(unsigned x=0;x<(1u<<(N-1));++x){
        int run=0;
        for(int i=0;i<N-1;++i){
            run=(x>>i&1)?run+1:0;
            cost[x]+=run;
        }
    }
}
inline bool below(const Word& a,const Word& b){
    unsigned x=0,y=0;
    for(int i=0;i<N;i++){
        x|=1u<<a[i];y|=1u<<b[i];
        if(!dominates[x][y])return false;
    }
    return true;
}
int naked(const Word& a,const Word& b){
    int h=0;
    for(int i=0;i<N;++i)if(a[i]==b[i]){
        int s=0;
        for(int j=0;j<i;++j)s+=int(b[j]>=b[i])-int(a[j]>=a[i]);
        h+=s==0;
    }
    return h;
}
int cycles(const Word& a,const Word& b){
    Word p;
    for(int i=0;i<N;i++)p[a[i]]=b[i]; // b a^{-1}, conjugate to a^{-1}b
    int c=0;
    bool seen[N]={};
    for(int i=0;i<N;i++)if(!seen[i]){
        ++c;
        for(int j=i;!seen[j];j=p[j])seen[j]=true;
    }
    return c;
}

// Place values from 11 downwards. Choosing the j-th available slot from
// the RIGHT contributes exactly j new inversions with the smaller values.
template<int rem,class F>void slots(Word& a,unsigned avail,int need,F& visit){
    if constexpr(rem==1){
        assert(need==0);
        a[countr_zero(avail)]=0; visit(a);
    }else{
        unsigned choices=avail;
        for(int j=0;j<rem && j<=need;++j){
            int i=31-countl_zero(choices);
            choices^=1u<<i;
            if(need-j>(rem-1)*(rem-2)/2)continue;
            a[i]=rem-1;
            slots<rem-1>(a,avail^(1u<<i),need-j,visit);
        }
    }
}
template<class F>void permute(int inv,F visit){
    Word a;
    slots<N>(a,(1u<<N)-1,inv,visit);
}

// Nonnegative KL corrections can be discarded for an upper bound.
// All computations stop at the requested threshold. Return min(cap,bound).
int bound(Word a,Word b,int d,int k,int cap){
    if(k==0)return below(a,b);
    int s=-1;
    while(true){
        if(d<=2*k)return 0;
        unsigned m=actual(b),r=m & ~actual(a);
        if(r){
            int i=31-countl_zero(r);
            swap(a[i],a[i+1]);--d;
            continue;
        }
        Word ai=inverseOf(a),bi=inverseOf(b);
        unsigned l=actual(bi)&~actual(ai);
        if(l){
            int i=31-countl_zero(l);
            swap(a[ai[i]],a[ai[i+1]]);--d;
            continue;
        }
        if(!below(a,b))return 0;
        assert(m);
        s=31-countl_zero(m);
        break;
    }
    swap(b[s],b[s+1]);
    int p=bound(a,b,d-1,k-1,cap);
    if(p>=cap)return cap;
    swap(a[s],a[s+1]);
    return p+bound(a,b,d,k,cap-p);
}
bool small(const Word& a,const Word& b,int d){
    int k=d/2;
    for(int j=0;j<2;j++){
        Word x=j?flip(b):a,y=j?flip(a):b;
        for(int i=0;i<2;i++){
            if(bound(x,y,d,k,5)<5 || bound(turn(x),turn(y),d,k,5)<5)return true;
            x=inverseOf(x);y=inverseOf(y);
        }
    }
    return false;
}

void printpair(FILE* f,int d,int c,int h,const Word& a,const Word& b){
    fprintf(f,"%d %d %d ",d,c,h);
    for(unsigned i:a)fputc("0123456789ab"[i],f);
    fputc(' ',f);
    for(unsigned i:b)fputc("0123456789ab"[i],f);
    fputc('\n',f);
}
long long mah[13][67];
void initCounts(){
    mah[0][0]=1;
    for(int i=1;i<=N;i++)for(int j=0;j<=66;j++)
        for(int a=0;a<i && a<=j;a++)mah[i][j]+=mah[i-1][j-a];
}
FILE *residual,*clean;
void row(int k){
    vector<unsigned> start(masks+1);
    permute(k,[&](const Word& a){++start[both(a)];});
    partial_sum(start.begin(),start.end(),start.begin());
    assert(start.back()==mah[N][k]);
    vector<Word> low(start.back());
    permute(k,[&](const Word& a){low[--start[both(a)]]=a;});
    assert(is_sorted(start.begin(),start.end()) && start.front()==0);
    for(int d=13;d>=3;d-=2){
        if(2*k+d>66)continue;
        Int upper=0,canon=0,matches=0,bru=0,selected=0,fresh=0,todo=0;
        permute(k+d,[&](const Word& b){
            ++upper;
            Word bi=inverseOf(b);
            if(!canonical(b,bi))return;
            ++canon;
            unsigned r=required(b),l=required(bi);
            if(cost[r]>k || cost[l]>k)return;
            unsigned f=(r<<(N-1))|l,complement=(masks-1)^f;
            // Take every submask of the complement of the two forced masks.
            for(unsigned v=complement;;v=(v-1)&complement){
                unsigned mask=f|v;
                for(unsigned j=start[mask];j<start[mask+1];++j){
                    ++matches;
                    const Word& a=low[j];
                    if(!below(a,b))continue;
                    ++bru;
                    int c=cycles(a,b),h=naked(a,b);
                    if(d-N+c>4 || N+c-2*h<d+2)continue;
                    ++selected;
                    if(h==0){
                        ++fresh;printpair(clean,d,c,h,a,b);
                    }
                    if(!small(a,b,d)){
                        ++todo;printpair(residual,d,c,h,a,b);
                    }
                }
                if(v==0)break;
            }
        });
        assert(upper==mah[N][k+d]);
        printf("%d %d %zu %lld %lld %lld %lld %lld %lld %lld\n",d,k,low.size(),upper,canon,matches,bru,selected,fresh,todo);
        fflush(stdout);fflush(residual);fflush(clean);
        assert(!ferror(residual)&&!ferror(clean)&&!ferror(stdout));
    }
    fprintf(stderr,"k=%d cumulative %.2f CPU seconds\n",k,double(clock())/CLOCKS_PER_SEC);
}
int main(int argc,char **argv){
    assert(argc==3);
    initialize();initCounts();
    residual=fopen(argv[1],"wx"); clean=fopen(argv[2],"wx");assert(residual && clean);
    puts("d k x w canonical_w masks comparable invariant h0 need_exact");
    for(int k=0;k<=31;++k)row(k);
    int a=fclose(residual),b=fclose(clean);assert(!a && !b);
}
