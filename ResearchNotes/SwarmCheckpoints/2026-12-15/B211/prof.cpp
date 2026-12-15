// Necessary spectral configurations with K=C53 and arbitrary phases.
// Assign two circle coordinates on ker Y. Their sum negated is the third.
#include <algorithm>
#include <string>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <ctime>
#include <cassert>
using namespace std;
using U=uint64_t; using I=int32_t;
constexpr int D=27,W=2*D;
constexpr U ALL=(U(1)<<53)-1;
constexpr int P[]={2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103};
struct Entry{int n,t,e;};struct Block{Entry a[25];int k;};Block block[D];
int up,lo,hi,lim,mode,nspec,spec[27];
int prevsize[53]{};int y[212],x[212][D],C[53][4],card[53];
int old[D][53];int col[D][24],nc[D];
long long duplicates=0;long long countN[D+1],trials,steps,split,rigid,dead,ecount;
clock_t start;
long long stats[28][5];double elapsed(){return double(clock()-start)/CLOCKS_PER_SEC;}
void report(const char *why){
 for(int w=2;w<=9;w++){printf("%d ",w);for(auto p:stats[w])printf("%lld,",p);puts("");}printf("dup=%lld ",duplicates);printf("%s y3=%d t=%.2f trials=%lld steps=%lld splits=%lld rigid=%lld bad=%lld E=%lld nodes",why,y[3],elapsed(),trials,steps,split,rigid,dead,ecount);
 for(int i=0;i<=up;i++){if(!countN[i])break;printf(" %d:%lld",i?P[i-1]:1,countN[i]);}puts("");fflush(stdout);
}
inline I checked(int64_t a){if(a>1000000000||a< -1000000000){report("OVERFLOW");abort();}return I(a);}
struct Eq{
 I a[W];int z,n;
 inline void make(int u,int v,int axis,int nprimes,int b){
    n=2*nprimes;z=b;
    for(int i=0;i<nprimes;i++){
      I t=x[u][i]-x[v][i];
      a[2*i]=(axis==1)?0:t;
      a[2*i+1]=(axis==0)?0:t;
    }
 }
};
struct Basis{
 U set;int z[W],axes;I a[W][W];
 void copy(const Basis& b){
   set=b.set;axes=b.axes;
   for(U t=set;t;t&=t-1){int i=__builtin_ctzll(t);memcpy(a[i],b.a[i],(i+1)*sizeof(I));z[i]=b.z[i];}
 }
 // Return value in Z/2 if a half-integer imposed on this vector, else -1.
 int val(Eq v)const{
   int s=0;
   for(int j=v.n-1;j>=0;j--){
      if(!v.a[j])continue;
      if(!(set>>j&1)||v.a[j]%a[j][j])return -1;
      int64_t r=v.a[j]/a[j][j];s^=int(r&1)*z[j];
      for(int k=0;k<j;k++)v.a[k]=checked(v.a[k]-r*a[j][k]);
   }
   return s;
 }
 void reduce(){
    for(U t=set;t;t&=t-1){
       int j=__builtin_ctzll(t);
       if(a[j][j]<0)for(int i=0;i<=j;i++)a[j][i]*=-1;
       for(int k=j-1;k>=0;k--){
           if(!a[j][k]||!(set>>k&1))continue;
           int64_t r=a[j][k]/a[k][k];if(a[j][k]%a[k][k]<0)r--;if(!r)continue;
           z[j]^=int(r&1)*z[k];
           for(int h=0;h<=k;h++)a[j][h]=checked(a[j][h]-r*a[k][h]);
       }
    }
 }
 bool insert(Eq v){
   for(int j=v.n-1;j>=0;j--){
      if(!v.a[j])continue;
      if(!(set>>j&1)){set|=U(1)<<j;memcpy(a[j],v.a,(j+1)*sizeof(I));z[j]=v.z;return true;}
      while(v.a[j]){
         int64_t r=v.a[j]/a[j][j];v.z^=int(r&1)*z[j];
         for(int k=0;k<=j;k++)v.a[k]=checked(v.a[k]-r*a[j][k]);
         if(v.a[j]){swap(v.z,z[j]);for(int k=0;k<=j;k++)swap(v.a[k],a[j][k]);}
      }
   }
   return v.z==0;
 }
};
inline bool acceptableE(int ex,const Basis &b,int i){
 if(ex<0||card[ex]<2)return true;
 // Necessary alternative: all pairs have an antipode, or there is
 // a character whose three phases have sum of modulus below one.
 // In the latter no pair may coincide or be antipodal.
 int possible=7;bool covered=true;int *r=C[ex];
 for(int j=1;j<card[ex];j++)for(int k=0;k<j;k++){
    bool can=false;
    for(int a=0;a<3;a++){
       Eq v;v.make(r[j],r[k],a,i,0);int t=b.val(v);
       if(t!=0)can=true;
       if(t>=0)possible&=~(1<<a);
    }
    covered&=can;
 }
 return covered||possible;
}
inline U rot(U x,int k){return ((x>>k)|(x<<(53-k)))&ALL;}
void dfs(int i,const Basis &b,int ex,U full);
struct Candidate{
 int s,n;Eq v[5];
 // size 2: s difference half.
 // size 3,4: paired difference is zero on s, half on another
 // coordinate, and the two antipodal pairs differ by half on s.
 void make(int i,int c,int axis,int j){
   s=axis;n=0;int *r=C[c];int t=(s+1)%3;
   if(card[c]==2){v[n++].make(r[0],r[1],s,i,1);return;}
   int a=1+j%3,d=1+(j+1)%3,e=1+(j+2)%3;
   if(card[c]==3){
      int m=j,l=(j+1)%3,f=(j+2)%3;
      v[n++].make(r[m],r[l],s,i,0);
      v[n++].make(r[m],r[l],t,i,1);
      v[n++].make(r[m],r[f],s,i,1);
   }else{
      v[n++].make(r[0],r[a],s,i,0);
      v[n++].make(r[0],r[a],t,i,1);
      v[n++].make(r[d],r[e],s,i,0);
      v[n++].make(r[d],r[e],t,i,1);
      v[n++].make(r[0],r[d],s,i,1);
   }
 }
 int test(const Basis& b)const{
   bool imposed=true;
   for(int k=0;k<n;k++){
      int val=b.val(v[k]);if(val<0)imposed=false;else if(val!=v[k].z)return -1;
   }
   return imposed;
 }
};
struct Cache{
 uint64_t gen=0,stamp[1024]{};string entries[1024],test;
 bool seen(int j,int ex,const Basis &b){
    test.clear();test.push_back(j);test.push_back(ex+1);test.push_back(b.axes);
    test.append(reinterpret_cast<const char*>(&b.set),sizeof(b.set));
    for(U t=b.set;t;t&=t-1){
       int d=__builtin_ctzll(t);
       test.push_back(b.z[d]);test.append(reinterpret_cast<const char*>(b.a[d]),sizeof(I)*(d+1));
    }
    auto k=hash<string>()(test)%1024;
    if(stamp[k]==gen&&test==entries[k]){duplicates++;return true;}
    stamp[k]=gen;entries[k]=test;return false;
 }
} memo[D];
void advance(int i,int j,const Basis& b,int ex,U full){
 if(j&&memo[i].seen(j,ex,b))return;
 while(j<nc[i]){
    int c=col[i][j];
    if(c==ex){j++;continue;}
    if((++steps&262143)==0&&elapsed()>lim){report("LIMIT");exit(2);}
    int n=0;Candidate opts[9];bool pass=false;
    int ns=min(3,b.axes+1),fix=-1,which=-1;
    if(card[c]>=3&&old[i][c]>=2){
       int *r=C[c];
       for(int k=0;k<(old[i][c]>=3?3:1);k++){
          int a=k,l=(k+1)%3;
          Eq v;v.make(r[a],r[l],0,i+1,0);int u=b.val(v);if(u<0)continue;
          v.make(r[a],r[l],1,i+1,0);int w=b.val(v);if(w<0)continue;
          if(!(u|w)){fix=-2;break;}
          fix=u==0?0:w==0?1:2;
          which=card[c]==3?k:(k==0?0:k==1?2:1);
          break;
       }
    }
    if(fix>=ns)ns=3;
    for(int s=0;s<ns&&!pass;s++)for(int k=0;k<(card[c]==2?1:3);k++){
       if(fix!=-1&&(s!=fix||k!=which))continue;
       opts[n].make(i+1,c,s,k);int u=opts[n].test(b);
       if(u>0){pass=true;break;}if(!u)n++;
    }
    if(pass){rigid++;++j;continue;}
    if(ex<0&&card[c]<4&&mode!=1){
       if(mode==2||acceptableE(c,b,i+1)){
          ecount++;advance(i,j+1,b,c,full);
       }
    }
    if(!n){dead++;return;}
    for(int k=0;k<n;k++){
       auto &w=opts[k];Basis t;t.copy(b);t.axes=max(t.axes,w.s+1);bool ok=true;
       for(int q=0;q<w.n;q++)if(!t.insert(w.v[q])){ok=false;break;}
       if(ok){split++;t.reduce();advance(i,j+1,t,ex,full);}
    }
    return;
 }
 if(mode==2||acceptableE(ex,b,i+1))dfs(i+1,b,ex,full);
}
void dfs(int i,const Basis& b,int ex,U full){
 ++countN[i];
 int D=1;for(int l=0;l<2*i;l++){if(!(b.set>>l&1)){D=0;break;}if(D<5)D*=abs(b.a[l][l]);}
 stats[i][D==0?0:D==1?1:D==2?2:D==4?3:4]++;
 if(i==up){
    if(countN[i]<=2){
       printf("candidate E=%d ",ex);for(int k=0;k<up;k++)printf("%d ",y[P[k]]);puts("");fflush(stdout);
       if(up==D){
          for(U g=b.set;g;g&=g-1){int t=__builtin_ctzll(g);printf("PIV %d z=%d",t,b.z[t]);for(int k=0;k<=t;k++)if(b.a[t][k])printf(" %d*%d",b.a[t][k],k);puts("");}
          report("FOUND");exit(0);}
    }
    return;
 }
 auto &B=block[i];U choices=!i?2:i==1?((U(1)<<hi)-(U(1)<<lo)):ALL;
 if(i>=7&&211/P[i]==211/P[i-1])choices&=ALL<<y[P[i-1]];
 if(i<nspec)choices&=U(1)<<spec[i];
 U taken=full;if(ex>=0&&card[ex]>=3)taken|=U(1)<<ex;
 for(int k=0;k<B.k&&choices;k++)if(B.a[k].e==1)choices&=~rot(taken,y[B.a[k].t]);
 while(choices){
    if((++trials&262143)==0&&elapsed()>lim){report("LIMIT");exit(2);}
    int v=__builtin_ctzll(choices);choices&=choices-1;
    int j=0;U nf=full,inter=0;
    for(;j<B.k;j++){
       auto [n,t,e]=B.a[j];int z=y[t]+e*v;y[n]=z%53;x[n][0]=x[t][0]+z/53;
       int c=y[n];if(card[c]>=4-(c==ex))break;
       if(!(inter&(U(1)<<c)))old[i][c]=card[c];
       C[c][card[c]++]=n;
       if(card[c]==4)nf|=U(1)<<c;
       inter|=U(1)<<c;
    }
    if(j==B.k){
       nc[i]=0;
       for(int m=4;m>=2;m--)for(U a=inter;a;a&=a-1){
         int c=__builtin_ctzll(a);
         if(card[c]==m)col[i][nc[i]++]=c;
       }
       memo[i].gen++;advance(i,0,b,ex,nf);
    }
    while(j)--card[y[B.a[--j].n]];
 }
}
int main(int argc,char **argv){
 if(argc<6||argc>33)return 1;
 nspec=argc-6;for(int j=0;j<nspec;j++)spec[j]=atoi(argv[6+j]);
 lo=atoi(argv[1]);hi=atoi(argv[2]);up=atoi(argv[3]);lim=atoi(argv[4]);mode=atoi(argv[5]);
 assert(lo>=0&&hi<=53&&lo<hi&&up<=D);
 for(int n=2;n<=211;n++){
   int i=D-1;while(i>=0&&n%P[i])i--;if(i<0)continue;
   int t=n,e=0;while(t%P[i]==0){t/=P[i];e++;}
   auto &b=block[i];assert(b.k<24);b.a[b.k++]={n,t,e};
   memcpy(x[n],x[t],sizeof(x[n]));if(i)x[n][i]=e;
 }
 card[0]=1;C[0][0]=1;Basis b{};start=clock();dfs(0,b,-1,0);report("DONE");
}
