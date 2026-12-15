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
 static constexpr int X=1<<14;
 vector<V> a,b,buf;vector<unsigned>stale;unsigned id=0;
 vector<uint16_t> result;
 int size=0,cap,h;
 long long cells=0;
 Dp(int c):a(c*4+10),b(c*4+10),buf(X),stale(X),result(1<<17),cap(c){
    assert(cap>=16 && cap<=2048);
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
    unsigned k=((state+1)*11400714819323198485ull) >>(64-14);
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

// Representative. Table B_z(t) extends through the 15 extra end positions.
struct Test {
 static constexpr int H=8192,b=H-1,T=2*b*b+b-2, W=1440, Z=1630;
 vector<vector<int>> bin,low;
 vector<int> repeats;
 vector<vector<int>> tab;
 Dp small,large;
 int stop,st=0,miss=0,tries=0,retries=0,done=0,MX=0;
 Test(int ca,int cb,int end): tab(Z+3,vector<int>(b+16)),small(ca),large(cb),stop(end){
   Data d(H,Z+4);
   for(int z=0;z<=Z;z++){
     for(int t=0;t<=b+15;t++)tab[z][t]=d.f[T+z*b+2*t];
     for(int t=7000;t+1024<=b;t++)if(tab[z][t]!=tab[z][t+1024]){
        cout<<"repeat fails at "<<z<<" "<<t<<endl;abort();
     }
   }
   low.assign(32,vector<int>(W));
   for(int w=0;w<32;w++)for(int z=0;z<W;z++)for(int t=0;t<=15;t++)
      low[w][z]|=int(d.f[b*(2048+w-z)-2*t])<<t;
   bin.assign(b,vector<int>(W));
   for(int z=0;z<W;z++){
      unsigned r=0;
      for(int t=b+14;t>=0;t--){
        r=((r<<1)|tab[z][t])&65535u;
        if(t<b)bin[t][z]=r;
      }
   }
 }
 int twice(int phase,int r,int start,int stop){
   int j=start;
   for(int i=0;i<2;i++){
     int r1=small.run(low[phase],bin[r],j,stop);
     if(!r1){
       retries++;
       r1=large.run(low[phase],bin[r],j,stop);
     }
     if(!r1)return 0;
     j=r1;
   }
   return j;
 }
 // For a fixed w, first cover the high y case z=0,...,p-1.
 // Then cover the low y case on z>=p+24. Compare w-h with p+4.
 void verify(int phase){
   vector<char>ok(b);
   int total=0;
   for(int r=0;r<b;r++){
      if(ok[r]) continue;
      int top=twice((phase+1)%32,r,0,W-24);
      int end=top?twice(phase,r,top+24,W):0;
      tries++;
      if(!end){
        if(miss++<12)cout<<"incomplete "<<phase<<" "<<r<<" "<<top<<endl;
        continue;
      }
      ok[r]=1;total++;MX=max(MX,end);
      for(int f=64;f<=1024;f*=2){
         if(r+f>=b||!equal(bin[r].begin(),bin[r].begin()+end,bin[r+f].begin()))continue;
         for(int p=r+f;p<b;p+=f){
            if(ok[p])continue;
            if(equal(bin[r].begin(),bin[r].begin()+end,bin[p].begin())){
               ok[p]=1;total++;
            }
         }
         break;
      }
   }
   done+=total;
   cout<<"profile "<<phase<<" passed "<<total<<" / "<<b<<" max width "<<MX<<" queries "<<tries<<" retries "<<retries<<" misses "<<miss<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
 }
};
int main(int argc,char**argv){
 if(argc<5)return 1;
 Test test(atoi(argv[3]),atoi(argv[4]),0);
 for(int j=atoi(argv[1]);j<=atoi(argv[2]);j++){
   test.verify(j);if(clock()>15*CLOCKS_PER_SEC)break;
 }
}
