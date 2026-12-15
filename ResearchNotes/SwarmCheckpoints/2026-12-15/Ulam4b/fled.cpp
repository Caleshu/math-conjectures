// Diagnostic only. Single-literal propagation near a sparse interval.
#include <algorithm>
#include <array>
#include <ctime>
#include <iostream>
#include <vector>
#include <string>
#include <cassert>
using namespace std;
struct Board{
 int b,M,C,T,K,N,L,lo,next=0,fail=-1,mode;
 array<int,5>D;
 vector<signed char> A;
 vector<int>Q;
 Board(int h,int k,int md):b(h-1),M(h+1),C(2*h),T(b*C-M),K(k),N((k+1)*T),L(k*T),lo(N),mode(md),D({0,2,M,C,T}),A(N){
   Q.reserve(N);
 }
 void put(int i,int s,int c){
  if(A[i]){if(s!=A[i]&&fail<0)fail=c;return;}
  A[i]=s;Q.push_back(i);
  if(s==1&&i<lo)lo=i;
 }
 void gate(int i){
  if(i<T||i>=N)return;
  int a=A[i],u=0,p=0,z=-1;
  for(int j=1;j<=4;j++){int y=i-D[j];u+=A[y]>0;if(!A[y])p++,z=y;}
  if(u>=2||(!p&&(u||i>lo||a!=1||mode&1)))put(i,u==1?1:-1,i);
  if(a==1&&u==1)for(int j=1;j<=4;j++){int y=i-D[j];if(!A[y])put(y,-1,i);}
  if(a==1&&!u&&p==1&&(i>lo||mode&1))put(z,1,i);
  if(a==-1&&p==1&&u<2)put(z,u==1?1:-1,i);
 }
 bool sat(){
   while(fail<0&&next<(int)Q.size()){
     int x=Q[next++];for(int d:D)gate(x+d);
   }
   return fail<0;
 }
 string co(int i){if(i<0)return "-";int y=N-1-i;return to_string(y/T)+"."+to_string(y%T);}
 void rollback(int m,int l){
    fail=-1;lo=l;
    while(Q.size()>m)A[Q.back()]=0,Q.pop_back();next=Q.size();
 }
 int trial(int i,int s){
    int a=Q.size(),l=lo;put(i,s,i);sat();int v=fail;
    rollback(a,l);return v;
 }
 void start(int a,int c){
    for(int i=L;i<N;i++)put(i,(i==N-1-a||i==N-1-c)?1:-1,-1);
    put(L-1,1,-1);sat();
    cout<<"start "<<co(fail)<<" lower "<<co(lo)<<" var "<<N-Q.size()<<endl;
 }
 void test(int lim,int zone){
    int rounds=0;
    while(rounds++<lim&&fail<0){
     int forced=0,calls=0,np=0;
     int l=L,dir=-1;if(mode&2)l=0,dir=1;
     for(int j=0;j<L;j++){
      int i=l+dir*j;if(i>=L||A[i]||((N-1-i)%T>=zone&&T-(N-1-i)%T>=zone))continue;
      if(++calls%5000==0&&clock()>7*CLOCKS_PER_SEC)return;
      int p=trial(i,1),q=p<0?trial(i,-1):-1;
      if(p<0&&q<0)continue;
      int s=p>=0?-1:1;forced++;
      put(i,s,-1);bool ok=sat();
      if((mode&4||!ok)&&np++<40)cout<<" "<<co(i)<<"="<<(s>0)<<" fail "<<co(max(p,q))<<" "<<co(fail)<<"\n";
      if(!ok)break;
     }
     cout<<rounds<<" forced "<<forced<<" remain "<<N-Q.size()<<" fail "<<co(fail)<<" lower "<<co(lo)<<" time "<<double(clock())/CLOCKS_PER_SEC<<endl;
     if(!forced)break;
    }
 }
};
int main(int argc,char**argv){
 int h=atoi(argv[1]),which=atoi(argv[2]),k=atoi(argv[3]),m=atoi(argv[4]),lim=atoi(argv[5]),w=argc>6?atoi(argv[6]):h;
 Board b(h,k,m);b.start(which==1?3*h-1:b.T-h+1,which==1?h+1:2*h);b.test(lim,w*2*h);
}
