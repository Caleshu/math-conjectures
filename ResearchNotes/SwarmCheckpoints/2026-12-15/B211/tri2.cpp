// AC3 implications on ordered state choices in two-factor disconnected packings
#include <vector>
#include <algorithm>
#include <cstdio>
#include <cassert>
#include <deque>
using namespace std;
struct Place {int x,y;};struct Step{int a,r;};
constexpr Step cases[]={{2,1},{3,1},{3,2},{4,2}};
constexpr int N=211;
struct Arc {int v;int supported[8];};
vector<Arc> arcs[N];
struct Sys{
    int D[N];
    bool prop(int iv,int m){
       deque<int> q;
       if((m&D[iv])==0)return false;
       D[iv]&=m;
       q.push_back(iv);
       while(!q.empty()){
           int i=q.front();q.pop_front();
           for(auto &e:arcs[i]){
              int j=e.v,m=D[j]&e.supported[D[i]];
              if(m==D[j])continue;
              if(!m)return false;
              D[j]=m;q.push_back(j);
           }
       }
       return true;
    }
    int countD(){return count(D,D+N,4);}
};
int main(){
  int count=0,non=0,nfreq[5][5]{},hist[N+1]{},ex=0;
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
      auto neigh=[](int x,int width,int period){x=abs(x);return x<=width||x>=period-width;};
      for(int i=0;i<N;i++){
          arcs[i].clear();
          auto [x,y]=v[i];
          for(int j=0;j<N;j++)if(i!=j&&neigh(x-v[j].x,a,4*a)&&neigh(y-v[j].y,b,53*b)){
             Arc e{};e.v=j;bool constr=false;
             for(int t=0;t<3;t++)for(int h=0;h<3;h++){
                 int X=x-v[j].x+(t==2)-(h==2),Y=y-v[j].y+(t>0)-(h>0);
                 if(near(X,a,4*a)&&near(Y,b,53*b)){constr=true;continue;}
                 for(int p=1;p<=7;p++)if(p>>t&1)e.supported[p]|=1<<h;
             }
             if(constr)arcs[i].push_back(e);
          }
      }
      int n=N,i0=0;
      for(int i=0;i<N;i++){
          Sys u;fill(u.D,u.D+N,7);assert(u.prop(i,4));
          int z=0;for(int dd:u.D)z+=(dd&1);if(z&&u.countD()<n)n=u.countD(),i0=i;
      }
      hist[n]++;
      if(n<N){
        if(nfreq[a][b]++<2)printf("EX a=%d b=%d r=%d s=%d k=%d l=%d i=%d pos=%d,%d n=%d\n",a,b,r,s,k,l,i0,v[i0].x,v[i0].y,n);
        non++;
      }
   }
  for(int i=0;i<=N;i++)if(hist[i])printf(" %d=%d",i,hist[i]);puts("");
  printf("DONE checked=%d not_strong=%d\n",count,non);
}
