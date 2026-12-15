#include <algorithm>
#include <vector>
#include <cstdio>
#include <cassert>
#include <bitset>
using namespace std;struct Step{int a,r;};struct Place{int x,y;};
constexpr Step cases[]={{2,1},{3,1},{3,2},{4,2}};
constexpr int N=211;
using B=bitset<N>; B R[2][N];
int main(){
  int count=0,non=0,nfreq[5][5]{},hist[N+1]{};
  for(auto [a,r]:cases)for(auto [b,s]:cases)if(a==2&&b==2)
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
      for(auto &rr:R)for(int i=0;i<N;i++){rr[i].reset();rr[i][i]=true;}
      for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i!=j){
          int dx=(v[j].x-v[i].x+6*a)%(4*a)-2*a,dy=(v[j].y-v[i].y+54*b)%(53*b)-b;
          if(dx==a&&dy>=2-b&&dy<b){R[0][i][j]=true;if(dy==0)R[1][i][j]=true;}
          if(dy==b&&dx>=2-a&&dx<a){R[1][i][j]=true;if(dx==0)R[0][i][j]=true;}
      }
      bool ch;
      do{
         ch=false;
         for(auto& rr:R)for(int h=0;h<N;h++)for(int i=0;i<N;i++)if(rr[i][h])rr[i]|=rr[h];
         for(int d=0;d<2;d++)for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(R[d][i][j]&&R[d][j][i]&&!R[1-d][i][j]){
            R[1-d][i][j]=true;ch=true;
         }
               for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i!=j){
              int dx=(v[j].x-v[i].x+6*a)%(4*a)-2*a,dy=(v[j].y-v[i].y+54*b)%(53*b)-b;
              auto force=[&](int d,int i,int j){if(!R[d][i][j]){R[d][i][j]=1;ch=true;}};
              if(dx==a&&dy==b){if(R[0][j][i])force(1,i,j);if(R[1][j][i])force(0,i,j);}
              if(dx==a&&dy==1-b&&R[1][i][j])force(0,i,j);
              if(dy==b&&dx==1-a&&R[0][i][j])force(1,i,j);
              if(dx==0||dy==0)for(int d=0;d<2;d++)if(R[d][i][j])force(1-d,i,j);
         }
      }while(ch);
      for(int i=0;i<N;i++)R[1][i]|=R[0][i];
      for(int h=0;h<N;h++)for(int i=0;i<N;i++)if(R[1][i][h])R[1][i]|=R[1][h];
      int n=0;
      for(int i=0;i<N;i++){bool ok=true;for(int j=0;j<i;j++)if(R[1][i][j]&&R[1][j][i]){ok=false;break;}n+=ok;}
      hist[n]++;
      if(n>1){
        if(nfreq[a][b]++<2)printf("EX a=%d b=%d r=%d s=%d k=%d l=%d n=%d\n",a,b,r,s,k,l,n);
        non++;
      }
   }
  for(int i=0;i<=N;i++)if(hist[i])printf(" %d=%d",i,hist[i]);puts("");
  printf("DONE checked=%d not_strong=%d\n",count,non);
}
