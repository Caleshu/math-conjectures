// Exact exhaustive envelope check for one singleton and an ordinal sum of
// directed triangles and individual doubled vertices. No incidence sampling.
// Build: c++ -std=c++17 -O3 check-ordinal-triangles.cpp -o /tmp/check-triangles
#define BG_ENVELOPE_ONLY
#include "check-three-arbitrary-outneighbors.cpp"

int main() {
  int count=0;
  for (int n=10;n<=49;++n) {
    P p=init(n);
    for (int t=0;t<=n/3;++t) {
      // Multiply by (1-q^2)/(1-q^6); polynomial since there are floor(n/3)
      // multiples of 3 among the factors [j]_{q^2} of the common factorial.
      if (t) p=mul_ratio(p,2,6);
      if (!envelope(n,p,n,4*t)) {
        cerr<<"FAIL n="<<n<<" triangles="<<t<<'\n';
        return 1;
      }
      ++count;
    }
    cout<<"n="<<n<<" t=0.."<<n/3<<" PASS"<<endl;
  }
  cout<<"All "<<count<<" pairs (n,t) passed; all singleton incidences covered.\n";
}
