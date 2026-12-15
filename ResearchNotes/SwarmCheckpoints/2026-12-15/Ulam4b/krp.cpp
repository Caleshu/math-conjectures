// Exploratory arithmetic test for a local transfer inequality.
#include <algorithm>
#include <array>
#include <vector>
#include <bitset>
#include <map>
#include <set>
#include <tuple>
#include <numeric>
#include <iostream>
#include <cassert>
#include <ctime>
using namespace std;
const int N=528;
int key(int x,int y){
 if(x>y)swap(x,y);
 return y*(y+1)/2+x;
}
const int P0=127;
struct V:array<short,N>{
 V(){fill(0);}void flip(int j){at(j)++;}void operator^=(const V &v){
   int f=0;
   for(int i=0;i<N;i++)if(v[i]){
    if(!f)f=(at(i)+P0)%P0+P0;
    at(i)=(at(i)-v[i]*f)%P0;
   }
 }
 void norm(int j){int c=1;
   while((at(j)*c+P0*P0)%P0!=1)c++;
   for(int t=j;t<N;t++)at(t)=(at(t)*c)%P0;
 }
 bool any()const{return any_of(begin(),end(),[](int x){return x;});}
};
array<V,N>B;
int rk=0;bitset<N>seen;
bool add(V w){
 for(int j=0;j<N;j++)if(w[j]){
  if(B[j][j])w^=B[j];
  else{rk++;w.norm(j);B[j]=w;return true;}
 }
 return false;
}
int limit,mode,print,level=0;
using D=array<int,4>;
unsigned L,mask;
int sr(unsigned x,int j){j%=L;return ((x<<j)|(x>>(L-j)))&mask;}
using P=array<int,32>;
P profile(int x,D d){
 P r;
 for(int i=0;i<L;i++){
  r[i]=16*(x>>i&1);
  for(int j=0;j<4;j++)r[i]|=(x>>((i+((mode&2)?L-d[j]:d[j]))%L)&1)<<j;
  if(mode&4)r[i]&=23;
 }
 return r;
}
int pairs=0;bool proc(unsigned x,unsigned y,D d){
 unsigned hits=0;
 for(unsigned u=x;u;u&=u-1)hits|=sr(y,__builtin_ctz(u));
 if(hits==mask)return false;
 P a=profile(x,d),b=profile(y,d);
 int rr=rk;pairs++;
 if(mode&8&&x!=y)return false;
 int g=gcd(L,(unsigned)d[3]);if(!(mode&1)&&g>1)return false;
 unsigned zeros=0;
 for(int n=0;n<L;n++)if(!(hits>>n&1)){
   zeros|=1u<<(n%g);
   if(mode&16)continue;
   for(int i=0;i<L;i++){
     int j=key(a[i],b[(L+n-i)%L]);
     if(seen[j])continue;
     V v;v[j]=1;add(v);seen[j]=1;
   }
 }
 for(int n=0;n<L;n++)if((zeros>>(n%g)&1)&&((mode&16)||(hits>>n&1))){
   V v;
   for(int i=0;i<L;i++)v.flip(key(a[i],b[(L+n-i)%L]));
   for(int j=0;j<N;j++)if(seen[j])v[j]=0;add(v);
 }
 if(rr<rk&&(print&1))cout<<"w "<<L<<" "<<d[0]<<" "<<d[1]<<" "<<d[3]<<" "<<x<<" "<<y<<" "<<rk<<endl;
 return rr<rk;
}
int cnt=0;
void run(){
 map<D,vector<unsigned>> words;
 vector<array<int,3>>triples;
 for(int a=0;a<L;a++)for(int d=0;d<L;d++){
    // Up to multiplication by units, d may be chosen to divide L.
    if(d&&L%d)continue;
    triples.push_back({a,(a+d)%int(L),(a+2*d)%int(L)});
    int r=(a+2*d)%int(L);
    if(d&&d*2!=L)triples.push_back({r,(a+d)%int(L),a});
 }
 for(unsigned x=1;x<=mask;x+=2){
   if(__builtin_popcount(x)*2>int(L))continue;
   unsigned a[32];bool ok=true;
   for(int i=0;i<L;i++)if((a[i]=sr(x,i))<x){ok=false;break;}
   if(!ok)continue;
   for(auto d:triples){
     unsigned A=a[d[0]],B=a[d[1]],C=a[d[2]],P=A&B|A&C|B&C;
     if(x&P)continue;
     unsigned u=(x^A^B^C)&~P;
     for(int t=0;t<L;t++)if((a[t]&~P)==u){
       D e{d[0],d[1],d[2],t};if(!(mode&1)&&gcd(L,(unsigned)t)!=1)continue;
       cnt++;
       vector<unsigned>&list=words[e];list.push_back(x);
       for(auto y:list)proc(x,y,e);
     }
   }
 }
}
int main(int argc,char**argv){
 int maxL=atoi(argv[1]);mode=atoi(argv[2]);print=argc>3?atoi(argv[3]):0;
 for(L=3;L<=maxL;L++){
  mask=(1u<<L)-1;run();
  cout<<"L "<<L<<" words "<<cnt<<" pairs "<<pairs<<" rk "<<rk<<" seen "<<seen.count()<<" t "<<double(clock())/CLOCKS_PER_SEC<<endl;
  if(clock()>9*CLOCKS_PER_SEC)break;
 }
 if(print&2){for(int i=0;i<32;i++)for(int j=0;j<=i;j++)if(!B[key(i,j)].any())cout<<" "<<i<<","<<j;cout<<endl;}
}
