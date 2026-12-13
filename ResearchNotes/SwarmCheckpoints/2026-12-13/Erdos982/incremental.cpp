// Single-threaded incremental SAT helper for local geometric experiments.
// Accept an upper wall-time in seconds, capped at 120. Each request is a
// line "N C", followed by C zero-terminated clauses. Reply on one line.
#include <cadical.hpp>
#include <algorithm>
#include <cstdlib>
#include <iostream>
#include <unistd.h>
int main(int argc,char**argv) {
  if (argc!=2) return 2;
  alarm(std::min(120,std::max(1,atoi(argv[1]))));
  std::ios::sync_with_stdio(false);
  std::cin.tie(nullptr);
  CaDiCaL::Solver sat;
  sat.set("quiet",1);
  int n,c;
  while(std::cin>>n>>c){
    if(n<1||n>250000||c<0||c>2000000) return 2;
    while(c--){
      int x;
      do{if(!(std::cin>>x)||x>n||x<-n)return 3; sat.add(x);}while(x);
    }
    int res=sat.solve();
    if(res!=10){std::cout<<res<<std::endl;return res==20?0:1;}
    std::cout<<"10 ";
    for(int i=1;i<=n;i++)std::cout<<(sat.val(i)>0?'1':'0');
    std::cout<<std::endl;
  }
  return 0;
}
