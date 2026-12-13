// Compile alongside certified.cpp. Input: connected graph6 records of order 11.
// Consecutive graphs differing only at vertex 10 reuse column space elimination.
#define main certified_main
#include "certified.cpp"
#undef main
#include <utility>
#include <limits>
struct Piv {
  Bits a[192];int ids[192],sz;
  Piv():sz(0){memset(a,0,sizeof(a));}
  inline void reset(int old){while(sz>old)a[ids[--sz]]={};}
  template<bool three> inline bool insert(Bits v){
    int i;
    while(v.a){
      i=__builtin_ctzll(v.a);Bits &p=a[i];if(!p.a)goto add;
      v.a^=p.a;v.b^=p.b;if(three)v.c^=p.c;
    }
    while(v.b){
      i=64+__builtin_ctzll(v.b);Bits &p=a[i];if(!p.b)goto add;
      v.b^=p.b;if(three)v.c^=p.c;
    }
    if(three)while(v.c){
      i=128+__builtin_ctzll(v.c);Bits &p=a[i];if(!p.c)goto add;
      v.c^=p.c;
    }
    return false;
    add: a[i]=v;ids[sz++]=i;return true;
  }
};
struct Record{
  char code[16];
  int a;
  int lb[6];
  inline bool operator<(const Record &o)const{return a<o.a;}
};
int pc[2048];
int lastedge[6][17500];
int agg[6][11];
int Cb[12][12],Dim[12][12];
long long batches=0,lowerhit[6]={},fneeded[6]={},method[20]={},calls[6]={};
void initialize(){
  init(11); prepare();
  for(int i=0;i<2048;i++)pc[i]=__builtin_popcount(i);
  for(int k=2;k<=5;k++)for(int j=0;j<(int)cols[k].size();j++){
    u64 t=cols[k][j].need>>45;
    lastedge[k][j]=t?__builtin_ctzll(t):10;
  }
  for(int i=0;i<=11;i++){
    Cb[i][0]=Dim[i][0]=1;
    for(int k=1;k<=i;k++){
      Cb[i][k]=Cb[i-1][k]+Cb[i-1][k-1];
      Dim[i][k]=max(0,Cb[i][k]-Cb[i][k-1]);
    }
  }
  assert(dim[2]==44&&dim[3]==110&&dim[4]==165&&dim[5]==132);
}
inline int mask10(const char *s){
  int t=((s[8]-63)&7)*128+(s[9]-63)*2+((s[10]-63)>>5);
  return t;
}
const int revbit(int x){int r=0;for(int i=0;i<10;i++)r=2*r+(x>>i&1);return r;}
int mtable[1024];
vector<Bits> group[11],base[11];
Piv work,sub;
void count5(const char* parent){
  selectMatchings(5,parent);
  memset(agg[5],0,sizeof(agg[5]));
  for(int j=0;j<masks[5].words;j++)for(u64 x=allowed[5][j];x;x&=x-1)
    agg[5][lastedge[5][64*j+__builtin_ctzll(x)]]++;
}
int nmatches(int k,int a){
  int cnt=agg[k][10];
  for(int x=mtable[a];x;x&=x-1)cnt+=agg[k][__builtin_ctz(x)];
  return cnt;
}
template<int k,bool tri=(k==4)> void scan(const char* parent,vector<Record>&q,int target){
  selectMatchings(k,parent);
  for(int j=0;j<11;j++){group[j].clear();base[j].clear();}
  for(int j=0;j<masks[k].words;j++)for(u64 x=allowed[k][j];x;x&=x-1){
    int p=64*j+__builtin_ctzll(x);
    int u=lastedge[k][p];group[u].push_back(bm3[k][p]);
  }
  for(int j=0;j<11;j++)agg[k][j]=(int)group[j].size();
  work.reset(0);
  for(auto &v:group[10]){
    work.insert<tri>(v);
    if(work.sz==Dim[10][k])break;
  }
  const int md=Dim[9][k-1];
  int prev=0,prevrank[11];std::fill(prevrank,prevrank+11,work.sz);
  bool built[10]={};
  for(Record &r:q){
    int flip=(r.a^prev);
    if(!flip){r.lb[k]=work.sz;continue;}
    int bit=31-__builtin_clz(flip);
    if(prev)work.reset(prevrank[bit]);
    int x=r.a;
    for(int l=bit;l>=0;--l){
      prevrank[l]=work.sz;
      if(work.sz>=target||!(x>>l&1))continue;
      int u=9-l;
      if(!built[u]){
        built[u]=true;
        sub.reset(0);
        for(auto &v:group[u]){
          if(sub.insert<tri>(v)){
            base[u].push_back(v);
            if(sub.sz>=md)break;
          }
        }
      }
      for(auto &v:base[u]){
        work.insert<tri>(v);
        if(work.sz>=target)break;
      }
    }
    prev=r.a;
    r.lb[k]=work.sz;
    lowerhit[k]+=work.sz>=target;
  }
}
int adj[11];
int comp(int S){
  int ncomp=0;
  while(S){
    int q=S&-S;S-=q;ncomp++;
    while(q){
      int y=q&-q;q-=y;int p=adj[__builtin_ctz(y)]&S; S-=p;q|=p;
    }
  }
  return ncomp;
}
void decode(const char *s){
  memset(adj,0,sizeof(adj));
  for(int j=1,p=0;j<11;j++)for(int i=0;i<j;i++,p++)if(((s[1+p/6]-63)>>(5-p%6))&1){
    adj[i]|=1<<j;adj[j]|=1<<i;
  }
}
int upper2(){
  int d=0,e=0;
  for(int i=0;i<11;i++){e+=pc[adj[i]];int a=comp(2047^(1<<i));d+=a*(a-1)/2;}
  return 45-d-(e>=22);
}
// For a leaf the recurrence is exact. At the end use a complete graph
// bound and the most restrictive star of forbidden coefficient rows.
int upper(int S,int k){
  int m=pc[S];
  if(k==0)return 1;
  if(m<2*k)return 0;
  int mind=m;
  for(int i=S;i;i&=i-1){
    int u=i&-i,nb=adj[__builtin_ctz(i)]&S;
    if(nb==0)return upper(S-u,k);
    if((nb&(nb-1))==0)return upper(S-u,k)+upper(S-u-nb,k-1);
    mind=min(mind,pc[nb]);
  }
  return Dim[m][k]-(mind<k?Dim[m-1-mind][k-1-mind]:0);
}
bool result3(int lo,int u2,int u4){
  return 21*lo*lo>=32*u2*u4||21*lo*110>=32*u2*165;
}
bool result4(int lo,int u3,int u5){
  return 24*lo*lo>=35*u3*u5||24*lo*165>=35*u3*132;
}
bool verify=true;
void finishbatch(vector<Record>&q){
  if(q.empty())return;
  batches++;
  char parent[16];strcpy(parent,q[0].code);
  parent[8]=63+((parent[8]-63)|7);parent[9]=126;parent[10]=95;
  sort(q.begin(),q.end());
  scan<3>(parent,q,101);scan<4>(parent,q,129);
  bool m5ready=false;
  for(Record &r:q){
    int l3=r.lb[3],l4=r.lb[4];graphs++;
    if(l3>=101&&l4>=129){method[0]++;continue;}
    int u2=44,u3=110,u4=min(165,nmatches(4,r.a)),u5=132;
    if(l4<129){
      if(!m5ready){count5(parent);m5ready=true;}
      u5=min(132,nmatches(5,r.a));
    }
    if(result3(l3,u2,u4)&&result4(l4,u3,u5)){method[1]++;continue;}
    decode(r.code);
    if(!result3(l3,u2,u4)){u2=min(44,upper2());u4=min(u4,upper(2047,4));}
    if(!result4(l4,u3,u5)){u3=min(u3,upper(2047,3));u5=min(u5,upper(2047,5));}
    if(result3(l3,u2,u4)&&result4(l4,u3,u5)){method[2]++;continue;}
    fneeded[3]+=!result3(l3,u2,u4);fneeded[4]+=!result4(l4,u3,u5);
    if(!verify){method[3]++;continue;}
    auto rq=[&](int k){calls[k]++;selectMatchings(k,r.code);return exact(k);};
    if(!result3(l3,u2,u4)){u2=rq(2);}
    if(!result3(l3,u2,u4)||!result4(l4,u3,u5)){u3=l3=rq(3);}
    if(!result3(l3,u2,u4)||!result4(l4,u3,u5)){u4=l4=rq(4);}
    if(!result4(l4,u3,u5)){u5=rq(5);}
    if(!result3(l3,u2,u4)||!result4(l4,u3,u5)){
      printf("CANDIDATE %s",r.code);for(int k=2;k<=5;k++)printf(" %d",rq(k));
      puts("");fflush(stdout);exit(30);
    }
    method[4]++;
  }
  q.clear();pace();
}
void report11(const char *s){
  printf("%s checked=%lld parents=%lld thresholds=%lld/%lld routes=%lld,%lld,%lld,%lld,%lld fallbacks=%lld/%lld Qcalls=%lld,%lld,%lld,%lld gmp=%lld cpu=%.3f wall=%.3f\n",
    s,graphs,batches,lowerhit[3],lowerhit[4],method[0],method[1],method[2],method[3],method[4],fneeded[3],fneeded[4],calls[2],calls[3],calls[4],calls[5],ngmp,cpu(),wall());fflush(stdout);
}
#ifndef AUDIT_MAIN
int main(int argc,char **argv){
  long long offset=argc>=2?atoll(argv[1]):0;
  if(argc>2)frac=max(.01,min(.25,atof(argv[2])));
  verify=!(argc>3&&atoi(argv[3])==0);
  long long delta=argc>4?atoll(argv[4]):1000000;assert(delta>0);
  initialize();for(int i=0;i<1024;i++)mtable[i]=revbit(i);
  char line[256];vector<Record> q;
  long long next=delta;
  while(fgets(line,sizeof(line),stdin)){
    line[strcspn(line,"\r\n")]=0;
    if(!line[0])continue;
    if(++seen<=offset)continue;
    assert(strlen(line)==11&&line[0]=='J');
    if(!q.empty()&&(memcmp(q[0].code,line,8)||((q[0].code[8]-63)^(line[8]-63))>>3)){
      finishbatch(q);
      if(graphs>=next){report11(line);next+=delta;}
    }
    Record r{};strcpy(r.code,line);r.a=mask10(line);q.push_back(r);
    if(q.size()>1024)finishbatch(q);
  }
  finishbatch(q);
  report11(verify?"FINISHED":"BENCH_ONLY");
  return 0;
}
#endif
