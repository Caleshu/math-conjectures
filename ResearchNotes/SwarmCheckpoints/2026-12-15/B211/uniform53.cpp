// Uniform phase except in one column. Each of the 53 columns has at most 4 labels.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <cassert>
#include <cstdint>
using namespace std;
using U=uint64_t;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
constexpr U ALL=(1ull<<53)-1;
struct State{
  U used[3],level[5],bad;
};
struct Slot{int n,rem,e;};
struct Block{int k;Slot a[24];};
Block block[27];
int h[212],phase[212],q,lo,hi,limit,stop,display,active;
long long cnt[28],nonzero[28],trials;
clock_t start;
double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(const char *m){
 printf("%s q=%d range=[%d,%d) h3=%d t=%.3f ",m,q,lo,hi,h[3],elapsed());for(int i=0;i<=stop;i++)printf("%d:%lld/%lld ",i?P[i-1]:1,cnt[i],nonzero[i]);puts("");fflush(stdout);
}
inline U roll(U z,int x){return ((z>>x)|(z<<(53-x)))&ALL;}
void dfs(int i,const State& s,bool has){
  cnt[i]++;nonzero[i]+=has;
  if(i==stop){
      if(display-->0){for(int j=0;j<i;j++)printf("%d.%d ",h[P[j]],phase[P[j]]);printf(" E=%d\n",s.bad?__builtin_ctzll(s.bad):-1);}
      return;
  }
  auto &b=block[i];
  for(int v=(!has&&i+1==active);v<(has?q:2);v++){
     U m=!i?2:i==1?((1ull<<hi)-(1ull<<lo)):ALL;
     U spoiled=0,seen=0;
     for(int j=0;j<b.k&&m;j++){
        auto [n,t,e]=b.a[j];int a=phase[n]=(phase[t]+v*e)%q;
        if(e!=1)continue;
        U bad=s.level[1]&~s.used[a];
        U forb=s.level[4];
        if(s.bad){forb|=(bad&~s.bad)|(s.bad&s.level[3]);}
        else {
           forb|=bad&s.level[3];
           // A second mismatching column makes a translate impossible.
           U z=roll(bad,h[t]);if(!(seen&(1ull<<h[t]))){m&=~(z&spoiled);spoiled|=z;seen|=1ull<<h[t];}
        }
        m&=~roll(forb,h[t]);
     }
     while(m){
        if((++trials&1048575)==0&&elapsed()>limit){report("LIMIT");exit(2);}
        int w=__builtin_ctzll(m);m&=m-1;State l=s;bool valid=true;
        for(int j=0;j<b.k;j++){
           auto [n,t,e]=b.a[j];
           int c=h[n]=(h[t]+w*e)%53;U z=1ull<<c;
           int a=phase[n];
           if(l.level[4]&z){valid=false;break;}
           if((l.level[1]&~l.used[a])&z){
              if(l.bad&&l.bad!=z){valid=false;break;}
              l.bad=z;
           }
           if((l.level[3]&l.bad)&z){valid=false;break;}
           l.used[a]|=z;
           l.level[4]|=l.level[3]&z;l.level[3]|=l.level[2]&z;l.level[2]|=l.level[1]&z;l.level[1]|=z;
        }
        if(valid)dfs(i+1,l,has||v);
     }
  }
}
int main(int argc,char**argv){
 if(argc!=8)return 1;
 q=atoi(argv[1]);lo=atoi(argv[2]);hi=atoi(argv[3]);active=atoi(argv[4]);stop=atoi(argv[5]);limit=atoi(argv[6]);display=atoi(argv[7]);
 assert((q==2||q==3)&&0<=lo&&lo<hi&&hi<=53&&1<=active&&active<=stop&&stop<=27);
 for(int n=2;n<=211;n++){
   int i=26;while(i>=0&&n%P[i])i--;
   if(i<0)continue;
   int t=n,e=0;while(t%P[i]==0){t/=P[i];e++;}
   auto &b=block[i];assert(b.k<24);b.a[b.k++]={n,t,e};
 }
 State s{};s.used[0]=s.level[1]=1;start=clock();
 dfs(0,s,false);report("DONE");
}
