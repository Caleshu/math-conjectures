// Independent exhaustive check: every four-element supplement to the fixed
// central diagonal, with direct intersection tests (not hitting-set DFS).
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <utility>
#include <vector>
using namespace std;
int main(){
 for(int n=12;n<=16;n++){
  vector<pair<int,int>> E;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)E.push_back({i,j});
  int N=E.size(),x=find(E.begin(),E.end(),make_pair(0,n/2))-E.begin();
  auto disjoint=[&](int i,int j){auto [a,b]=E[i];auto [c,d]=E[j];return a!=c&&a!=d&&b!=c&&b!=d&&((a<c&&c<b)==(a<d&&d<b));};
  using W=unsigned __int128; vector<W> checks;
  auto bit=[](int a){return W(1)<<a;};
  for(int a=0;a<N;a++)for(int b=a+1;b<N;b++)if(a!=x&&b!=x&&!disjoint(a,b)&&!(disjoint(a,x)&&disjoint(b,x))){
   W mask=bit(a)|bit(b);for(int j=0;j<N;j++)if(disjoint(a,j)&&disjoint(b,j))mask|=bit(j);checks.push_back(mask);
  }
  auto weight=[](W v){return __builtin_popcountll((uint64_t)v)+__builtin_popcountll((uint64_t)(v>>64));};
  sort(checks.begin(),checks.end(),[&](W a,W b){return weight(a)<weight(b);});
  uint64_t tested=0,valid=0;for(int a=0;a<N;a++)if(a!=x)for(int b=a+1;b<N;b++)if(b!=x)for(int c=b+1;c<N;c++)if(c!=x)for(int d=c+1;d<N;d++)if(d!=x){
   tested++; W m=bit(a)|bit(b)|bit(c)|bit(d);bool ok=true;for(W q:checks)if(!(m&q)){ok=false;break;}valid+=ok;
  }
  cout<<n<<" "<<tested<<" "<<valid<<"\n";if(valid)return 1;
 }
}
