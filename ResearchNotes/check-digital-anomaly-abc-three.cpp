// Scan the complete ABC@home corpus in its documented "c a" format.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using U=uint64_t;
using W=__uint128_t;

U mul(U a,U b,U n){return W(a)*b%n;}
U power(U a,U e,U n){U r=1;while(e){if(e&1)r=mul(r,a,n);a=mul(a,a,n);e>>=1;}return r;}
bool prime(U n){
  if(n<2)return false;
  for(U p:{2,3,5,7,11,13,17,19,23,29,31,37})if(n%p==0)return n==p;
  U d=n-1,s=0;while(!(d&1)){d>>=1;++s;}
  // Deterministic in this range: Sorenson–Webster, arXiv:1509.00864.
  for(U a:{2,3,5,7,11,13,17,19,23,29,31,37}){
    U x=power(a,d,n);
    if(x==1||x==n-1)continue;
    bool pass=false;for(U i=1;i<s;i++){x=mul(x,x,n);if(x==n-1){pass=true;break;}}
    if(!pass)return false;
  }return true;
}
U rho(U n){
  for(U p:{2,3,5,7,11,13,17,19,23,29,31,37}) if(n%p==0)return p;
  for(U c=1;;++c){
    auto f=[&](U x){return (mul(x,x,n)+c)%n;};
    U x=2,y=2,d=1;
    for(unsigned iter=0;d==1&&iter<250000;iter++){
      x=f(x);y=f(f(y));d=std::gcd(x>y?x-y:y-x,n);
    }
    if(d>1&&d<n)return d;
  }
}
void factor(U n,std::vector<U>& out){
  if(n==1)return;
  if(prime(n)){out.push_back(n);return;}
  U p=rho(n);factor(p,out);factor(n/p,out);
}
W powi(U a,int e){W r=1;while(e--)r*=a;return r;}
U root(W n,int e,U hi){U l=0;while(l<hi){U m=l+(hi-l+1)/2;if(powi(m,e)<=n)l=m;else hi=m-1;}return l;}
int main(){
  constexpr U limit=1000000000000000000ULL, baseMax=1122462048;
  U u,v,last=0, rows=0,gaps=0,survivedW=0,survivedFull=0,matches=0;
  std::ios::sync_with_stdio(false);std::cin.tie(nullptr);
  while(std::cin>>u>>v){
    if(u>=limit||u<last||v==0||v>=u||v>u-v) return 2;
    last=u; ++rows;
    U w=u-v;
    if(v>31622||powi(v,4)>=w)continue;
    if(std::gcd(v,w)!=1)return 3;
    ++gaps;
    W v2=W(v)*v,g=1;
    std::vector<U> wps;factor(w,wps);std::sort(wps.begin(),wps.end());
    W prod=1;for(U p:wps){if(!prime(p))return 4;prod*=p;}if(prod!=w)return 5;
    bool reject=false;
    for(size_t i=0;i<wps.size();){
      size_t j=i+1;while(j<wps.size()&&wps[j]==wps[i])j++;
      unsigned e=3*((j-i+5)/6);
      while(e--){g*=wps[i];if(g*v2>=w){reject=true;break;}}
      if(reject)break;
      i=j;
    }
    if(reject)continue;
    ++survivedW;
    std::vector<U> ups;factor(u,ups);std::sort(ups.begin(),ups.end());
    prod=1;for(U p:ups){if(!prime(p))return 6;prod*=p;}if(prod!=u)return 7;
    for(size_t i=0;i<ups.size();){
      size_t j=i+1;while(j<ups.size()&&ups[j]==ups[i])j++;
      unsigned e=(3-(j-i)%3)%3;
      while(e--){g*=ups[i];if(g*v2>=w){reject=true;break;}}
      if(reject)break;
      i=j;
    }
    if(reject)continue;
    ++survivedFull;
    W N0=g*u;
    U B0=root(N0,3,baseMax);
    if(powi(B0,3)!=N0){if(N0>powi(baseMax,3))continue;return 8;}
    U tmax=std::min(root((w-1)/(g*v2),3,baseMax),baseMax/B0);
    if(!tmax)continue;
    W rhs=(W(w)+B0*g*v2-1)/(B0*g*v2);
    if(powi(tmax,4)<rhs)continue;
    U tmin=root(rhs-1,4,baseMax)+1;
    matches+=tmax-tmin+1;
    std::cout<<"surviving core and multiplier interval "<<u<<" "<<v<<" "<<w<<" "<<U(g)<<" "<<B0<<" "<<tmin<<" "<<tmax<<"\n";
  }
  std::cout<<"rows="<<rows<<" gap_pass="<<gaps<<" w_filter_pass="<<survivedW<<" full_g_filter_pass="<<survivedFull<<" matches="<<matches<<"\n";
  if(!std::cin.eof()||rows!=14482065)return 9;
}
