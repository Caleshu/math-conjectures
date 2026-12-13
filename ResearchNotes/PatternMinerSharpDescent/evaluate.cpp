#ifdef NDEBUG
#error Recompile with assertions enabled
#endif
// Exact coefficients using the Kazhdan--Lusztig descent recurrence.
// ./evaluate candidates.txt > values.txt
// ./evaluate --compare path-values.txt checks all path coefficients.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cstring>
#include <map>
#include <tuple>
#include <unordered_map>
using namespace std;

using P=uint64_t;
using Z=int64_t;
int n;
constexpr int bit(int i){return 1<<i;}
constexpr int tri(int m){return m*(m-1)/2;}
inline int at(P x,int i){return (x>>(4*i))&15;}
inline P put(int a,int i){return P(a)<<(4*i);}
inline P swapij(P x,int i,int j){
    int t=at(x,i)^at(x,j);
    return x^put(t,i)^put(t,j);
}
inline P inv(P x){P t=0;for(int i=0;i<n;i++)t|=put(i,at(x,i));return t;}
inline int descent(P x){
    int m=0;for(int i=0;i<n-1;i++)m|=int(at(x,i)>at(x,i+1))<<i;return m;
}
inline int ell(P x){
    int a=0,mask=0;
    for(int i=n-1;i>=0;--i){int b=bit(at(x,i));a+=popcount(unsigned(mask&(b-1)));mask|=b;}
    return a;
}
inline P readword(const char *s){
    assert(int(strlen(s))==n);
    int m=0;P w=0;
    for(int i=0;i<n;++i){
        int a=s[i]<'a'?s[i]-'0':s[i]-'a'+10;
        assert(0<=a&&a<n);m|=bit(a); w|=put(a,i);
    }
    assert(m==bit(n)-1);
    return w;
}
// Prefix ranks R_p(i,j) = number of values >= j in first i positions.
// 12 lanes of 5 bits each, with the high bit set when upper >= lower.
constexpr P one(int v){return ((P(1)<<(5*v+5))-1)/31;}
constexpr P guard=one(11)*16;
inline bool le(P x,P w){
    P r=guard;
    for(int i=0;i<n-1;++i){
        r+=one(at(w,i))-one(at(x,i));
        if((r&guard)!=guard)return false;
    }
    return true;
}
struct Key {
    P xk,w;
    bool operator==(const Key&)const=default;
};
struct Hash {
    size_t operator()(Key a)const{
        return ((a.xk*0xa0761d6478bd642fULL)^(a.w*0xe7037ed1a0b428dbULL))>>2;
    }
};
unordered_map<Key,Z,Hash> memo;
Z coefficient(P x,P w,int d,int k);

struct Correction {
    P x,u;
    int s,d,k,lu;
    Z value;
    int rd,ld;
    void subtract(P z,int g){
        assert(g>0 && g%2 && g<=2*k-1 && at(z,s)>at(z,s+1));
        Z low=coefficient(x,z,d-1-g,k-(g+1)/2);
        if(!low)return;
        Z top=coefficient(z,u,g,(g-1)/2);
        assert(top>=0 && low>0 && top<=value/low);
        value-=top*low;
    }
    // All correction indices for g=ell(u)-ell(z)>=3 have
    // Des(z) containing Des(u), on both sides, or mu(z,u)=0.
    void longer(int i,int free,P z,int lz,P lo,P hi){
        if(lz>lu-3 || lz+tri(n-i)<lu-(2*k-1))return;
        if(i==n){
            if((lu-lz)%2==1)subtract(z,lu-lz);
            return;
        }
        // If a is a left descent of u, a+1 must precede a in z.
        int choices=free & ~(ld & (free>>1));
        if(i && (rd & bit(i-1)))choices&=bit(at(z,i-1))-1;
        for(;choices && value;choices&=choices-1){
            int a=countr_zero(unsigned(choices));
            P l=lo+one(a)-one(at(x,i)),h=hi+one(at(u,i))-one(a);
            if((l&guard)!=guard || (h&guard)!=guard) continue;
            longer(i+1,free^bit(a),z|put(a,i),
                   lz+popcount(unsigned(free&(bit(a)-1))),l,h);
        }
    }
    Z corrected(){
        if(value==0 || !le(x,u))return value;
        // Gap one: downward strong covers of u with a right descent at s.
        for(int i=0;i<n && value;i++){
            int maxBelow=-1;
            for(int j=i+1;j<n && value;j++){
                if(at(u,j)>=at(u,i) || at(u,j)<=maxBelow)continue;
                maxBelow=at(u,j);
                P z=swapij(u,i,j);
                if(at(z,s)>at(z,s+1) && le(x,z))subtract(z,1);
            }
        }
        if(k>=2 && value){
            lu=ell(u);rd=descent(u)|bit(s);ld=descent(inv(u));
            longer(0,bit(n)-1,0,0,guard,guard);
        }
        return value;
    }
};
Z coefficient(P x,P w,int d,int k){
    if(!k)return d>=0 && le(x,w);
    int r;
    while(true){
        if(d<=2*k)return 0;
        r=descent(w);
        int m=r&~descent(x);
        if(!m){
            P xi=inv(x),wi=inv(w);
            m=descent(wi)&~descent(xi);
            if(!m)break;
            x=xi;w=wi;
        }
        int t=countr_zero(unsigned(m));
        x=swapij(x,t,t+1); --d;
    }
    if(!le(x,w))return 0;
    Key key{x|(P(k)<<48),w};
    auto it=memo.find(key);
    if(it!=memo.end())return it->second;
    assert(r && d==ell(w)-ell(x));
    int s=countr_zero(unsigned(r));
    P u=swapij(w,s,s+1);
    Z value=coefficient(swapij(x,s,s+1),u,d,k)+coefficient(x,u,d-1,k-1);
    assert(value>=0 && value<=(Z(1)<<ell(w)));
    Correction terms{x,u,s,d,k,0,value,0,0};
    return memo[key]=terms.corrected();
}
void example(const char *a,const char *b,initializer_list<int> expected){
    n=int(strlen(a));memo.clear();P x=readword(a),w=readword(b);
    int d=ell(w)-ell(x);assert(int(expected.size())==(d+1)/2);
    int j=0;
    for(int v:expected){
        auto got=coefficient(x,w,d,j++);
        if(got!=v){fprintf(stderr,"mismatch %s %s degree %d got %lld expected %d\n",a,b,j-1,(long long)got,v);abort();}
    }
}
void controls(){
    example("0123","2301",{1,1});
    example("0213","2301",{1,1});
    example("0123","3210",{1,0,0});
    example("0432187659","4670891235",{1,10,29,29,8});
    example("0432187659","4678091235",{1,14,60,96,43,4});
    example("2106543987","5678901234",{1,10,43,86,84,37,5});
    example("032187654ba9","3580ab162794",{1,10,38,71,70,32,4});
    example("031287654ba9","3508ab162794",{1,9,30,48,38,12,0});
    example("032187654ba9","3508ab162794",{1,8,23,32,22,6});
    n=12;
    P x=readword("032187654ba9"),u=readword("3508ab162794");
    for(const char *word:{"0321a8654b97","03218b6547a9"}){
        P z=readword(word);
        int a=ell(z)-ell(x),b=ell(u)-ell(z);
        assert(a%2==1 && b%2==1 && a+b==12 && le(x,z) && le(z,u) && at(z,2)>at(z,3));
        assert(coefficient(x,z,a,a/2)==1 && coefficient(z,u,b,b/2)==1);
    }
    fprintf(stderr,"controls passed\n");
}
int main(int argc,char **argv){
    controls();
    if(argc==1)return 0;
    bool compare=argc==3 && !strcmp(argv[1],"--compare");
    if(!compare && argc!=2)return 1;
    FILE *f=fopen(argv[compare?2:1],"r");assert(f);
    int d,l,c,h,rows=0;
    char a[16],b[16];
    if(compare){
        n=12;
        while(fscanf(f,"%d%d%d%15s%15s",&d,&c,&h,a,b)==5){
            P x=readword(a),w=readword(b);
            assert(le(x,w) && ell(w)-ell(x)==d && (d==11||d==13));
            memo.clear();
            for(int j=0;j<=d/2;++j){
                int expected;
                if(fscanf(f,"%d",&expected)!=1 || coefficient(x,w,d,j)!=expected){
                    fprintf(stderr,"path check failed at %s %s index %d\n",a,b,j);
                    return 1;
                }
            }
            ++rows;
        }
        assert(feof(f)&&!ferror(f)&&rows==2356);
        fprintf(stderr,"All %d path polynomials agree with the descent recurrence.\n",rows);
        return 0;
    }
    while(fscanf(f,"%d%d%d%d%15s%15s",&n,&d,&l,&c,a,b)==6){
        assert(n>=3 && n<=12 && 3<=d && d<=13 && d%2==1);
        P x=readword(a),w=readword(b);
        assert(le(x,w)&&ell(x)==l&&ell(w)==l+d && d-n+c<=4 && n+c>=d+2);
        memo.clear();
        Z v=coefficient(x,w,d,d/2);
        printf("%d %d %d %d %s %s %lld\n",n,d,l,c,a,b,(long long)v);
        if(v>4){fprintf(stderr,"exception %s %s\n",a,b);return 1;}
        ++rows;
    }
    assert(feof(f)&&!ferror(f)&&rows==60451);
    if(fflush(stdout)!=0 || ferror(stdout))return 2;
    fprintf(stderr,"All %d exact leading coefficients at most four.\n",rows);
}
