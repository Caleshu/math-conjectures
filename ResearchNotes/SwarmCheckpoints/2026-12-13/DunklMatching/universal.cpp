// First possible nonsaturated index for a graph with k-1 universal vertices.
// Prove the stronger D-normalized inequality by a polynomial certificate.
// All graphs, no bound on the sizes or number of connected components left.
// For k<=8 all operations fit signed 128 bits, see the accompanying note.
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <ctime>
#include <set>
#include <thread>
#include <vector>
using namespace std;
using Z=__int128_t;
using ll=long long;
using A=array<int,10>;
using V=array<ll,12>;
static auto start=chrono::steady_clock::now();
static double cpu(){return clock()/double(CLOCKS_PER_SEC);}
static double wall(){return chrono::duration<double>(chrono::steady_clock::now()-start).count();}
static double fraction=.025;
static void pace(){
  static double prev=0,last=0;
  double now=cpu();if(now-prev<.006)return;
  double wait=(now-prev)/fraction-(wall()-last);
  if(wait>0)this_thread::sleep_for(chrono::duration<double>(wait));
  prev=cpu();last=wall();
}
static int k,d,deg,nvar,level,dy,dz;
static ll C[256][21];
static ll calls,pos,neg,total,shifts,checks;
static bool large;
static vector<Z> val;
static set<A> possible;
static vector<A> minimal;

static int indexOf(const A& x){
  int ix=0,s=0;
  for(int i=0;i<d;i++){s+=x[i];ix+=(int)C[s+i][i+1];}
  return ix;
}
static void show(const A& x){
  printf(" [");for(int i=0;i<d;i++)printf("%s%d",i?",":"",x[i]);printf("]");
}
static int weight(const A& x){
  int s=0;for(int i=0;i<d;i++)s+=x[i]*(i+1);return s;
}
static Z sample(const A& x){
  // X_a is the number of components of size a, after allowing k-1
  // fixed singletons. A further y components have order >=k+2 and
  // z is their combined excess above k+2.  In this branch, y=1+u.
  V v{};v[0]=1;v[1]=-1;
  int n0=k-1+weight(x);
  for(int a=1;a<=d;a++)for(int h=0;h<x[a-1]+(a==1?k-1:0);h++)
    for(int i=k+1;i>=1;i--)for(int j=max(0,i-a);j<i;j++)v[i]+=v[j];
  Z sum=0;
  for(int u=0;u<=dy;u++){
    int y=large?u+1:0;
    if(large)for(int i=1;i<=k+1;i++)v[i]+=v[i-1];
    ll m=v[k],b=1LL*(k+1)*y*m;
    // Q_(a-2) / Q_a = (1-t^(a-1))/(1-t^(a+1)).
    for(int a=2;a<=d;a++)if(x[a-1]){
      ll h=0;
      for(int p=k;p>=0;p-=a+1)h+=v[p]-(p>=a-1?v[p-a+1]:0);
      b+=1LL*(a-1)*x[a-1]*h;
    }
    int n=n0+(k+2)*y;
    for(int z=0;z<=dz;z++){
      int N=n+z;
      ll D=C[N][k]-C[N][k-1];
      Z f=Z(k+1)*(N+1-2*k)*(v[k+1]+b+z*m)*D
         -Z(N+1-k)*(N-2*k-1)*m*(2*D-m);
      sum+=((dy+dz-u-z)%2?-1:1)*f*C[dy][u]*C[dz][z];
    }
  }
  return sum;
}
// Enumerate the simplex |x|<=level using colex ranks on the increasing
// positions i + sum_{j<=i} x_j. On an axis line, vary only x_axis.
template<class Func>void each(int i,int rem,A& x,int axis,Func &f){
  if(i<0){if((++calls&1023)==0)pace();f(x,rem);return;}
  if(i==axis){x[i]=0;each(i-1,rem,x,axis,f);return;}
  for(int v=0;v<=rem;v++){x[i]=v;each(i-1,rem-v,x,axis,f);}
}
template<class Func>void simplex(int axis,Func f){
  A x{};each(d-1,level,x,axis,f);
}
template<class Func>void box(int i,A& x,const A& upper,Func& f,ll factor){
  if(i==d){f(x,factor);return;}
  for(int v=0;v<=upper[i];v++){
    x[i]=v;box(i+1,x,upper,f,factor*C[upper[i]][v]);
  }
}
static void oneSlice(){
  level=deg-dy-dz;
  val.resize(C[level+d][d]);
  int expected=0;
  simplex(-1,[&](A& x,int){int i=indexOf(x);assert(i>=0&&i<(int)val.size());expected++;val[i]=sample(x);});
  assert(expected==(int)val.size());
  for(int axis=0;axis<d;axis++){
    simplex(axis,[&](A& x,int rem){
      if(!rem)return;
      int ix[24];
      for(int i=0;i<=rem;i++){x[axis]=i;ix[i]=indexOf(x);}
      x[axis]=0;
      for(int h=1;h<=rem;h++)for(int i=rem;i>=h;i--)val[ix[i]]-=val[ix[i-1]];
    });
  }
  total+=val.size();
  for(Z v:val)pos+=v>0;
  if(large){
    for(Z v:val)if(v<0){
      printf("NEGATIVE large k=%d dy=%d dz=%d\n",k,dy,dz);exit(1);
    }
    return;
  }
  // The smaller branch needs only finitely many shifts. Collect all
  // indices whose upward orthant contains a negative coefficient.
  simplex(-1,[&](A& x,int){
    if(val[indexOf(x)]<0){
      neg++;
      A sub{};auto put=[&](const A& a,ll){possible.insert(a);};
      box(0,sub,x,put,1);
    }
    int w=weight(x);
    if(w<k+3)return;
    int i=0;while(!x[i])i++;
    if(w-(i+1)<k+3)minimal.push_back(x);
  });
  for(auto &a:minimal){
    shifts++;
    for(auto &beta:possible){
      Z r=0;A sub{};
      auto add=[&](const A& g,ll factor){
        int s=0;A ab{};
        for(int i=0;i<d;i++){ab[i]=beta[i]+g[i];s+=ab[i];}
        if(s<=level)r+=val[indexOf(ab)]*factor;
      };
      box(0,sub,a,add,1);checks++;
      if(r<0){printf("NEGATIVE small k=%d",k);show(a);show(beta);puts("");exit(1);}
    }
  }
}

int main(int argc,char**argv){
  int to=argc>1?atoi(argv[1]):7;
  int from=argc>3?atoi(argv[3]):3;
  if(argc>2)fraction=max(.005,min(.2,atof(argv[2])));
  assert(3<=from&&from<=to&&to<=8);
  for(int n=0;n<256;n++){
    C[n][0]=1;for(int i=1;i<=min(20,n);i++){
      Z x=Z(C[n-1][i-1])+C[n-1][i];
      if(n>32&&i>8)continue;
      assert(x<9000000000000000000LL);C[n][i]=(ll)x;
    }
  }
  for(k=from;k<=to;k++){
    d=k+1;deg=2*k+2;
    for(int big=0;big<=1;big++){
      large=big;pos=neg=total=shifts=checks=0;
      possible.clear();minimal.clear();
      for(dy=0;dy<=(big?deg:0);dy++){
        for(dz=0;dz<=(big?deg-dy:0);dz++)oneSlice();
      }
      nvar=d+2*big;assert(total==C[deg+nvar][nvar]);
      printf("PASS k=%d large=%d coefficients=%lld positive=%lld initialNegative=%lld shifts=%lld rechecked=%lld cpu=%.3f wall=%.3f\n",
        k,big,total,pos,neg,shifts,checks,cpu(),wall());fflush(stdout);
    }
  }
}
