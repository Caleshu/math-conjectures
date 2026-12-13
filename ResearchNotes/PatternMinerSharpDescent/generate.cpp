#ifdef NDEBUG
#error Recompile with assertions enabled
#endif
// Lexicographic, fixed-inversion enumeration. Build with c++ -std=c++20 -O3.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <vector>
using namespace std;
using P = uint64_t;
using Count = unsigned long long;
constexpr int MaxN=12;
inline int pos(P p,int j){return (p>>(4*j))&15;}
inline P put(int val,int j){return P(val)<<(4*j);}
constexpr int bit(int i){return 1<<i;}
constexpr int tri(int n){return n*(n-1)/2;}
constexpr P unit(int val){return ((P(1)<<(5*(val+1)))-1)/31;}
constexpr P guard=unit(MaxN-1)*16;
constexpr auto units=[](){array<P,MaxN> a{};for(int i=0;i<MaxN;i++)a[i]=unit(i); return a;}();
inline P inverse(P p,int n){P y=0;for(int i=0;i<n;i++) y|=put(i,pos(p,i));return y;}
inline P rc(P p,int n){P y=0;for(int i=0;i<n;i++) y=(y<<4)|(n-1-pos(p,i));return y;}
inline int desc(P p,int n){
    int mask=0;
    for(int i=0;i+1<n;i++) mask|=int(pos(p,i)>pos(p,i+1))<<i;
    return mask;
}
inline int forced(P p,int n){
    int mask=desc(p,n);
    for(int i=0;i+2<n;i++) mask|=3*int(pos(p,i)>pos(p,i+2))<<i;
    return mask;
}
inline int cycleCount(P x,P w,int n){
    P xi=inverse(x,n);
    int free=bit(n)-1,c=0;
    while(free){
        int i=countr_zero(unsigned(free));
        ++c;
        do{free^=bit(i); i=pos(xi,pos(w,i));}while(free&bit(i));
    }
    return c;
}
inline bool belowUncompressed(P x,P w,int n){
    P r=guard;
    for(int i=0;i<n;i++){
        int a=pos(x,i), b=pos(w,i);
        r+=units[b]-units[a];
        if((r&guard)!=guard || (a==b && ((r>>(5*a))&31)==16))return false;
    }
    return true;
}
template<int N,int I=0,typename Func> inline void enumerate(int mask,int debt,P p,P inv, Func& process){
    if constexpr (I==N){process(p,inv);}
    else{
        int minDigit=max(0,debt-tri(N-I-1)), maxDigit=min(N-1-I,debt);
        int options=mask;
        for(int j=0;j<minDigit;++j)options&=options-1;
        for(int j=minDigit;j<=maxDigit;++j){
            int a=countr_zero(unsigned(options));
            options&=options-1;
            enumerate<N,I+1>(mask^bit(a),debt-j,p|put(a,I),inv|put(I,a),process);
        }
    }
}
int minLen[1<<MaxN];
void init(){
    for(int i=0;i<bit(MaxN);++i){
        int k=i;
        while(k){
            minLen[i]+=popcount(unsigned(k));k&=k>>1;
        }
    }
}
struct Slot{P x;int previous;};
constexpr char alphabet[]="0123456789ab";
void show(FILE *f,P p,int n){
    for(int i=0;i<n;++i) fputc(alphabet[pos(p,i)],f);
}
// Each line of the candidate file gives m, d, ell(x), c, then x and w
// in zero-based one-line notation. A and B are lower and upper counts.
FILE *out;
unsigned long long total=0;
template<int N>void run(int d,int k){
    constexpr int M=bit(2*N-2);
    vector<int> head(M,-1);
    vector<Slot> lower;
    // Mahonian enumeration is exact for each inversion number.
    lower.reserve(N==12?6300000:600000);
    Count totx=0,totw=0,keptw=0,matches=0,survive=0,eligible=0;
    auto add=[&](P x,P xi){
        ++totx;
        // Arbitrary total order given by reading the last position first.
        // Ties on x retain ALL w.
        if(x>xi || x>rc(x,N) || x>rc(xi,N)) return;
        int m=desc(x,N)|(desc(xi,N)<<(N-1));
        lower.push_back({x,head[m]});
        head[m]=int(lower.size())-1;
    };
    enumerate<N>(bit(N)-1,k,0,0,add);
    auto visit=[&](P w,P wi){
        ++totw;
        int a=forced(w,N),b=forced(wi,N);
        // A run of h adjacent descents forces h(h+1)/2 inversions.
        if(minLen[a]>k||minLen[b]>k)return;
        ++keptw;
        int f=a|(b<<(N-1));
        // Enumerate all supersets of the required right and left masks.
        for(int m=f;m<M;m=(m+1)|f){
            for(int i=head[m];i>=0;i=lower[i].previous){
                ++matches;
                P x=lower[i].x;
                if(!belowUncompressed(x,w,N)) continue;
                ++survive;
                int c=cycleCount(x,w,N);
                if(d-N+c>4 || N+c<d+2)continue;
                ++eligible;
                fprintf(out,"%d %d %d %d ",N,d,k,c);
                show(out,x,N); fputc(' ',out); show(out,w,N); fputc('\n',out);
            }
        }
    };
    enumerate<N>(bit(N)-1,k+d,0,0,visit);
    total+=eligible;
    printf("%d %d %d %llu %zu %llu %llu %llu %llu %llu\n",N,d,k,totx,lower.size(),totw,keptw,matches,survive,eligible);
    fflush(stdout);
    if(fflush(out)!=0 || ferror(out)) abort();
}
template<int N>void all(){
    for(int d=13;d>=3;d-=2){
        if(d>N+3)continue;
        for(int k=0;2*k+d<=tri(N);++k)run<N>(d,k);
    }
    if constexpr (N>3)all<N-1>();
}
int main(int argc,char **argv){
    init();
    if(argc!=2 || !(out=fopen(argv[1],"wx")))return 1;
    puts("m d k A A_canon B B_fit masks comparable_unc candidates");
    all<12>();
    if(fclose(out)!=0)return 2;
    fprintf(stderr,"%llu candidates, %.2f CPU seconds\n",total,double(clock())/CLOCKS_PER_SEC);
}
