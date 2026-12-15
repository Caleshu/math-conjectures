// One diagonal move in a rectangular packing with both deficit sets disconnected.
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cassert>
using namespace std;
struct Place {int x,y;};struct Step{int a,r;};
constexpr Step cases[]={{2,1},{3,1},{3,2},{4,2}};
int main(){
  int count=0,non=0;
  for(auto [a,r]:cases)for(auto [b,s]:cases)
   for(int k=1;k<=2;k++)for(int l=1;l<=51;l++){
      vector<Place> v;
      for(int i=0;i<4;i++)for(int j=0;j<53;j++){
         bool x0=i<k,x1=i>=k&&i<3,y0=j<l,y1=j>=l&&j<52;
         if(x0&&!y0)v.push_back({a*i,b*j});
         if(!x0&&y1)v.push_back({a*i,b*j+s});
         if(!x1&&y0)v.push_back({a*i+r,b*j});
         if(x1&&!y1)v.push_back({a*i+r,b*j+s});
      }
      assert(v.size()==211);count++;
      auto near=[](int x,int width,int period){x=abs(x);return x<width||x>period-width;};
      bool bad=false;
      for(int sign:{1,-1}){
          bool u[211]{};int q[211]{},n=1;u[0]=1;
          for(int j=0;j<n;j++){
             auto [x,y]=v[q[j]];
             for(int p=0;p<211;p++)if(!u[p]&&near(x+sign-v[p].x,a,4*a)&&near(y+sign-v[p].y,b,53*b)){u[p]=1;q[n++]=p;}
          }
          if(n<211){
             if(non<5)printf("EX a=%d b=%d r=%d s=%d k=%d l=%d sign=%d n=%d\n",a,b,r,s,k,l,sign,n);
             bad=true;break;
          }
      }
      if(bad)non++;
   }
  printf("DONE checked=%d not_strong=%d\n",count,non);
}
