// Independent audit of the 3T to 4T argument. No code from the fast checker.
// C++17. Leave assertions on. Usage: ./audit_extension [first last]
#ifdef NDEBUG
#error Assertions are needed
#endif
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <ctime>
using namespace std;
using word=uint16_t;
using row=vector<word>;
constexpr int H=8192, B=H-1, W=1440, Z=1680;
constexpr int T=2*B*B+B-2;
using big=int64_t;
// A and B in square.md. For an odd index i<T the companion i+b may
// exceed T. The odd equation only uses earlier odd bits and even
// bits at most i-M. The same induction therefore still applies.
bool first(int h,big i){
    if(i<0) return false;
    int parity=i%2;
    i+=parity*(h-1);
    int u=i/2%h,v=i/(2*h);
    return !(u&v) && (parity?(u<v || (v&1)):(u>=v || (u&1)));
}
// Build f_{T+bz+2t} by successive rows, with the scalar exact-one rule.
struct Layer {
    int h,b;
    big T;
    vector<vector<unsigned char>> data;
    int at(int z,int t) const{
        if(t>=b){z+=2;t-=b;}
        return data[z+2][t];
    }
    Layer(int h):h(h),b(h-1),T(2LL*b*b+b-2),data(Z+3,vector<unsigned char>(b)) {
        for(int z=-2;z<=-1;z++)for(int t=0;t<b;t++){
            big x=T+big(b)*z+2*t;
            if(x<T){
                assert(first(h,x)==(t==1 || (t==0 && z==-2)));
            }
            data[z+2][t]=(t==1 || (t==0 && z==-2));
        }
        for(int z=0;z<=Z;z++){
            data[z+2][0]=(z==0)?1:(z==1)?0:data[z][b-1]+data[z-1][b-1]+data[z-2][b-1]+first(h,big(b)*z)==1;
            for(int t=1;t<b;t++){
                int cnt=first(h,big(b)*z+2*t);
                for(int c=0;c<=2;c++)cnt+=data[z+2-c][t-1];
                data[z+2][t]=(cnt==1);
            }
        }
    }
};
// Independent scalar states. u,v are the two unknown rows. Column 0 is
// older. Preserve time 15. A state uses four full 16-bit words.
struct State {
    word u[2],v[2];
    uint64_t code() const{return uint64_t(u[0])<<48 | uint64_t(v[0])<<32 | uint64_t(u[1])<<16 | v[1];}
};
struct Table{
    array<State,6000> items;
    array<unsigned,32768> index{};
    int count=0;
    unsigned base=0;
    void clear(){base+=6001;count=0;if(base>4000000000U){index.fill(0);base=6001;}}
    void insert(State x){
        auto c=x.code(),u=c^(c>>37);
        u^=u<<23;
        unsigned i=(u*0xd1342543de82ef95ULL)>>49;
        while(index[i]>base){
            if(items[index[i]-base-1].code()==c)return;
            i=(i+1)%index.size();
        }
        assert(count<int(items.size()));
        items[count++]=x;index[i]=base+count;
    }
};
// A separate implementation also offering a completely scalar mode.
// Five gates in a block see three five-bit words of additional inputs.
struct Gate{
    word a[2][32768];
    Gate(){
        for(int initial=0;initial<2;initial++)for(int m=0;m<32768;m++){
            int r=initial;
            for(int t=0;t<5;t++){
                int sum=(r>>t)+((m>>t)&1)+((m>>(5+t))&1)+((m>>(10+t))&1);
                if(sum==1) r|=2<<t;
            }
            a[initial][m]=r>>1;
        }
    }
    int chunk(int x,int y,int z,int prev)const{
        return a[prev&1][(x&31)+((y&31)<<5)+((z&31)<<10)];
    }
    int column(int x,int y,int z,int bit,int height,bool scalar)const{
        int w=bit;
        if(scalar){
            for(int t=0;t<height;t++){
               int k=(w>>t)+((x>>t)&1)+((y>>t)&1)+((z>>t)&1);
               if(k==1)w|=2<<t;
            }
            return w;
        }
        w|=chunk(x,y,z,bit)<<1;
        if(height>5)w|=chunk(x>>5,y>>5,z>>5,w>>5)<<6;
        if(height>10)w|=chunk(x>>10,y>>10,z>>10,w>>10)<<11;
        return w&((2<<height)-1);
    }
} gate;
Table leftSet,rightSet;
int reject(const row& mask,const row& known,int start,int end,int ceiling,bool scalar){
    Table *old=&leftSet,*now=&rightSet;
    old->clear();old->insert({{0,0},{0,0}});
    int a=-1,b=-1;
    for(int z=start;z<end;z++){
        now->clear();
        int h=min(15,1+min(a,b));
        for(int j=0;j<old->count;j++){
            auto &s=old->items[j];
            for(int d=0;d<2;d++){
                word v=gate.column(s.v[0],s.v[1],known[z]>>1,d,h,scalar);
                for(int e=0;e<=1-(mask[z]&1);e++){
                    word u=gate.column(s.u[0],s.u[1],v>>1,e,h,scalar);
                    if(!(u&mask[z]))now->insert({{s.u[1],u},{s.v[1],v}});
                }
            }
        }
        if(!now->count)return z+1;
        swap(old,now);a=b;b=h;
        while(old->count>ceiling){
            --b;assert(b>=0);a=min(a,b);now->clear();
            for(int j=0;j<old->count;j++){
                auto s=old->items[j];
                for(int i=0;i<=1;i++){s.u[i]&=(2<<b)-1;s.v[i]&=(2<<b)-1;}
                now->insert(s);
            }
            swap(old,now);
        }
    }
    return -1;
}
vector<row> nearMask(32,row(W)),known(B,row(W));
int twice(int phase,int time,int l,int r,bool deep,bool scalar){
    for(int j=0;j<2;j++){
        int e=deep?-1:reject(nearMask[phase],known[time],l,r,176,scalar);
        if(e<0)e=reject(nearMask[phase],known[time],l,r,1450,scalar);
        if(e<0)return -1;
        l=e;
    }
    return l;
}
int test(int w,int r,bool scalar){
    for(bool deep:{false,true}){
        int e=twice((w+1)%32,r,0,W-24,deep,scalar);
        if(e>0){
            int x=twice(w,r,e+24,W,deep,scalar);
            if(x>0)return x;
        }
    }
    return -1;
}
void masks(const Layer& d){
    for(int w=0;w<32;w++)for(int z=0;z<W;z++)for(int t=0;t<16;t++)
        if(first(H,B*(w-z+2048)-2*t))nearMask[w][z]|=1<<t;
    for(int y=5;y<=2*B;y++)if(y<=H-20||y>=H+5)
        for(int t=0;t<16;t++)assert(first(H,B*y-2*t)==((nearMask[(y+int(y>=H+5))%32][0]>>t)&1));
    for(int z=0;z<=Z;z++){
        for(int v=7000;v+1024<B;v++)assert(d.at(z,v)==d.at(z,v+1024));
        if(z<W)for(int t=0;t<B;t++)for(int r=0;r<16;r++)known[t][z]|=d.at(z,t+r)<<r;
    }
}
void lift(const Layer& d){
    Layer d2(2*H);
    for(int t=0;t<d2.b;t++){
        int t0=t<7100?t:d2.b-t<=64?B-(d2.b-t):7100+(t-7100)%1024;
        for(int z=0;z<=Z;z++){
            assert(d.at(z,t0)==d2.at(z,t));
            if(z<=Z-2 && (t==7099 || t>=d2.b-65 || t%107==0))
                for(int s=0;s<=16;s++)assert(d.at(z,t0+s)==d2.at(z,t+s));
        }
    }
}
void repair(const Layer& d){
    int count=0;
    for(int s=0;s<B;s++)for(int v=-1;v<1444;v++){
        int hits=0;
        for(int j=1;j<=15 && hits<2;j+=2){
            int u=B-j,k=(u>s),t=s-u+k*B;
            for(int a=6;a<=236 && hits<2;a++){
                int q=B*(2*B+1-a-2*k)+2*u;
                if(!first(H,q) || !d.at(v+a,t))continue;
                for(int c:{2,B+2,2*H})assert(q+c<T && first(H,q+c));
                hits++;
            }
        }
        if(hits<2){
            int w=v+2*(s==B-1);
            assert(w>=6);
            int t=(s+1)%B;
            assert(twice(w%32,t,0,min(W,w-4),false,true)>0);
            count++;
        }
    }
    assert(count==53);
}
int main(int argc,char** argv){
    int lo=0,hi=31;
    if(argc==3){lo=atoi(argv[1]);hi=atoi(argv[2]);}
    assert(0<=lo&&lo<=hi&&hi<=31);
    Layer d(H);
    masks(d);
    if(!lo){lift(d);repair(d);cout<<"Insertion and 53 repairs checked"<<endl;}
    vector<int> order(B);
    iota(order.begin(),order.end(),0);
    sort(order.begin(),order.end(),[](int x,int y){return known[x]<known[y];});
    vector<int> same(B,0);
    for(int i=1;i<B;i++){
        auto &a=known[order[i]],&b=known[order[i-1]];
        while(same[i]<W && a[same[i]]==b[same[i]])same[i]++;
    }
    for(int w=lo;w<=hi;w++){
        int used=W+1,n=0;
        for(int i=0;i<B;i++)if(same[i]<used){
            int r=order[i];
            used=test(w,r,false);
            assert(used>0);
            if(n%31==0)assert(used==test(w,r,true));
            n++;
        }
        cout<<"Phase "<<w<<" succeeded for "<<B<<" times, "<<n<<" distinct tests, CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
}
