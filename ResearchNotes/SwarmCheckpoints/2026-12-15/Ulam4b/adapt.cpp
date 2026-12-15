#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iostream>
#include <vector>
#include <ctime>
#include <map>
using namespace std;
struct Data { int h,b,T;vector<uint8_t> f;
    Data(int a,int width=600):h(a),b(h-1),T(2*b*b+b-2),f(T+(width+3)*b+16) {
        f[0]=1;
        for(int i=1;i<(int)f.size();i++){
            int n=0;
            for(int a:{2,b+2,2*b+2,T})if(i>=a)n+=f[i-a];
            f[i]=n==1;
        }
    }
};

struct Dp {
 using V=uint64_t;
 static constexpr int L=15;
 static constexpr int R=2*L;
 static constexpr V word=(V(1)<<L)-1,pairmask=(V(1)<<R)-1;
 static constexpr int X=1<<18;
 vector<V> a,b,buf;vector<unsigned>stale;unsigned id=0;
 vector<uint16_t> result;
 int size=0,cap,h;
 long long cells=0;
 Dp(int c):a(c*4+10),b(c*4+10),buf(X),stale(X),result(1<<17),cap(c){
    assert(cap<=32768);
    for(int y=0;y<(1<<17);y++){
        int r=y>>16;
        for(int i=0;i<8;i++) r|=((r^(y>>8))&y&(1<<i))<<1;
        result[y]=r;
    }
 }
 int launch(int start,int y,int ok,int h){
    int v=result[(start<<16)|((y&255)<<8)|(ok&255)];
    if(h>8)v|=int(result[((v&256)<<8)|(y&65280)|((ok>>8)&255)])<<8;
    return v&((2<<h)-1);
 }
 void reset(){
    a[0]=0;size=1;h=0;
 }
 inline void add(V state,int &cnt){
    unsigned k=((state+1)*11400714819323198485ull)>>(64-18);
    while(stale[k]==id&&buf[k]!=state) k=(k+1)&(X-1);
    if(stale[k]!=id){stale[k]=id;buf[k]=state;b[cnt++]=state;}
 }
 int advance(int need,int mask,int top){
    int cnt=0;id++;cells+=size;
    int force=mask>>1;
    for(int j=0;j<size;j++){
        V tail=a[j]>>R,both=tail^(a[j]&pairmask),twice=tail&(a[j]&pairmask);
        int x=both&word,y=both>>L,f=twice&word,g=twice>>L;
        int ym=y^force,ya=~((y&force)|g);
        for(int c=0;c<=1;c++){
            int v=launch(c,ym,ya,top);
            int q=v>>1,xm=x^q,xa=~((x&q)|f);
            for(int t=0;t<=int(!(need&1));t++){
                int u=launch(t,xm,xa,top);
                if(u&need)continue;
                V state=tail|(V(u&word)<<R)|(V(v&word)<<(R+L));
                add(state,cnt);
            }
        }
    }
    a.swap(b);size=cnt;
    return cnt;
 }
 // Truncation forgets high bits on both columns and gives a superset.
 int truncate(int height){
    int cnt=0;id++;
    V m=((V(2)<<height)-1)*(1+(V(1)<<L)+(V(1)<<R)+(V(1)<<(R+L)));
    for(int j=0;j<size;j++)add(a[j]&m,cnt);
    a.swap(b);size=cnt;return cnt;
 }
 int run(vector<int>&A,vector<int>&B,int base=0,int stop=99999,int Lmax=15){
    reset();int p=-1,q=-1;
    for(int i=base;i<min(stop,int(A.size()));i++){
        int top=min(Lmax,min(p,q)+1);
        if(!advance(A[i],B[i],top))return i+1;
        p=q;q=top;
        while(size>cap){q--;p=min(p,q);assert(q>=0);truncate(q);}
    }
    return 0;
 }
};
int main(int argc,char**argv){
 if(argc<6)return 1;
 int W=atoi(argv[1]),H=atoi(argv[2]),cap=atoi(argv[3]),z=atoi(argv[4]),h=atoi(argv[5]),T;
 Data d(h);T=d.T;
 Dp dp(cap);
 auto start=clock();int w,r;
 while(cin>>w>>r){
   vector<int>A(W),B(W);
   for(int i=0;i<W;i++)for(int t=0;t<=H;t++){
     A[i]|=d.f[(w-i-z)*d.b-2*t]<<t;
     B[i]|=d.f[T+(z+i)*d.b+2*(r+t)]<<t;
   }
   int k=dp.run(A,B,0,W,H);
   int p=k>0?dp.run(A,B,k,W,H):0;
   int o=p>0?dp.run(A,B,p,W,H):0;
   cout<<w<<" "<<r<<" first="<<k<<" second="<<p<<" third="<<o<<" cells="<<dp.cells<<" cpu="<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
   dp.cells=0;
   if(clock()-start>8*CLOCKS_PER_SEC)break;
 }
}
