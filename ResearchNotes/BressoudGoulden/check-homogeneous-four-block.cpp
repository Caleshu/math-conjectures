// Place beside check-three-arbitrary-outneighbors.cpp at Lab commit 888f9297.
#define BG_ENVELOPE_ONLY
#include "check-three-arbitrary-outneighbors.cpp"

// Input has the appropriate [n]_{q^2}! factor. Ratio is exact here.
P four_block_correction(const P& p) {
  P y(p.size());
  for (int j=0; j<int(p.size()); ++j) {
    y[j]=p[j];
    Z a=at(p,j-2); a+=a; a+=a;
    y[j]+=a;
    y[j]+=at(p,j-4);
    y[j]-=at(y,j-4);
  }
  return y;
}

int main(int argc,char** argv) {
  const int first=argc>1?atoi(argv[1]):10, last=argc>2?atoi(argv[2]):49;
  assert(10<=first && first<=last && last<=49);
  const bool one_only=argc>3;
  int count=0;
  for (int n=first;n<=last;++n) {
    P by_four=init(n);
    for (int u=1;u<=(one_only?1:n/4);++u) {
      by_four=four_block_correction(mul_ratio(by_four,2,6));
      P p=by_four;
      for (int t=0;t<=(one_only?0:(n-4*u)/3);++t) {
        if (t) p=mul_ratio(p,2,6);
        if (!envelope(n,p,n,4*(t+u))) {
          cerr<<"FAIL n="<<n<<" t="<<t<<" u="<<u<<'\n';
          return 1;
        }
        ++count;
      }
    }
    cout<<"n="<<n<<" PASS"<<endl;
  }
  cout<<"Exact checks passed: "<<count<<'\n';
}
