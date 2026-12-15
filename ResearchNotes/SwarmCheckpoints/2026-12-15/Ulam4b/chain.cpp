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
  int L,cap,n;V one,mask,mask2; vector<V>a,b,stamp;vector<int>stale;int id=0;
  int maxcount,steps; long long cells;
  Dp(int l,int c):L(l),cap(c),one(1),mask((one<<l)-1),mask2((one<<(2*l))-1){
   assert(L<=15);a.resize(cap+10);b.resize(cap+10);
   for(n=2;n<4*cap;n*=2);
   stamp.resize(n);stale.resize(n);maxcount=steps=cells=0;
  }
  // z-2 and z-1 words packed in low 4L bits
  int run(vector<int> &A,vector<int>&B,int base=0){
   int s=1;a[0]=0;int maxi=0;
   for(int i=0;i+base<int(A.size());i++){
     int top=min(L,i/2),m=(1<<top)-1,need=A[i+base];
     int size=0;
     id++;steps++;cells+=s;maxcount=max(maxcount,s);
     for(int j=0;j<s;j++){
        V tail=a[j]>> (2*L),both=tail^(a[j]&mask2),twice=tail&(a[j]&mask2);
        int x=both&mask,y=both>>L,f=twice&mask,g=twice>>L;
        int force=B[i+base]>>1;
        // for V(t+1) XOR V(t) if x2+external<=1 otherwise 0
        int ym=(y^force)&~g,ya=~((y&force)|g);
        for(int c=0;c<=1;c++){
          int v=c;
          for(int t=0;t<top;t++)v|=(((v^ym)&ya)&(1<<t))<<1;
          int q=v>>1;int xm=(x^q)&~f,xa=~((x&q)|f);
          for(int t=0;t<=int(!(need&1));t++){
             int u=t;
             int z=0;
             for(;z<top;z++){
              u|=(((u^xm)&xa)&(1<<z))<<1;
              if(u&need)break;
             }
             if(u&need)continue;
             V st=tail|(V(u&mask)<<(2*L))|(V(v&mask)<<(3*L));
             int hash=int(((st+1)*11400714819323198485ull)>>39)&(n-1);
             while(stale[hash]==id&&stamp[hash]!=st)hash=(hash+1)&(n-1);
             if(stale[hash]!=id){
               stale[hash]=id;stamp[hash]=st;
               b[size++]=st;
               if(size>=cap)return -i-1;
             }
          }
        }
     }
     if(!size)return i+1;
     swap(a,b);s=size;
   }
   return 0;
  }
};
int main(int argc,char**argv){
 if(argc<6)return 1;
 int W=atoi(argv[1]),H=atoi(argv[2]),cap=atoi(argv[3]),z=atoi(argv[4]),h=atoi(argv[5]),T;
 Data d(h);T=d.T;
 Dp dp(H,cap);
 auto start=clock();int w,r;
 while(cin>>w>>r){
   vector<int>A(W),B(W);
   for(int i=0;i<W;i++)for(int t=0;t<=H;t++){
     A[i]|=d.f[(w-i-z)*d.b-2*t]<<t;
     B[i]|=d.f[T+(z+i)*d.b+2*(r+t)]<<t;
   }
   int k=dp.run(A,B);
   int p=k>0?dp.run(A,B,k):0;
   cout<<w<<" "<<r<<" first="<<k<<" second="<<p<<" max="<<dp.maxcount<<" cells="<<dp.cells<<" cpu="<<double(clock()-start)/CLOCKS_PER_SEC<<endl;
   dp.cells=0;dp.maxcount=0;
   if(clock()-start>8*CLOCKS_PER_SEC)break;
 }
}
