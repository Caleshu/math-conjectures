/* For valid min-degree-2 graphs (no (M+1)-subset with induced min degree >= 2), report:
   max edges overall vs h(n) - (2M-1-n) [candidate statement S'],
   and classify by b = #(deg>=3) and kstar = |2-core of C[B]|. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, M; static unsigned adj[32];
static void parse(const char *s){ int i,j,bit=0,v=0; const char *p=s; n=*p++-63; memset(adj,0,sizeof adj);
  for(j=1;j<n;j++) for(i=0;i<j;i++){ if(bit==0){v=*p++-63; bit=6;} bit--; if((v>>bit)&1){adj[i]|=1u<<j; adj[j]|=1u<<i;} } }
static int ok(unsigned S){ unsigned T=S; while(T){int v=__builtin_ctz(T); T&=T-1; if(__builtin_popcount(adj[v]&S)<2) return 0;} return 1; }
static int valid(void){ int k=M+1; if(k>n) return 1; unsigned S=(1u<<k)-1, lim=1u<<n;
  while(S<lim){ if(ok(S)) return 0; unsigned c=S&-S, r=S+c; S=(((r^S)>>2)/c)|r; } return 1; }
static unsigned core(unsigned S){ int ch=1; while(ch){ch=0; unsigned T=S; while(T){int v=__builtin_ctz(T); T&=T-1; if(__builtin_popcount(adj[v]&S)<2){S&=~(1u<<v); ch=1;}}} return S; }
int main(int argc,char**argv){ M=atoi(argv[1]); char line[256]; long nv=0; int maxe=-1; char best[256]="";
  int caseMax[4]={-1,-1,-1,-1}; long caseCnt[4]={0}; char caseEx[4][256]; /* 0:b<=M-1 1:kstar>=M+2 2:kstar<=M-1 3:kstar==M */
  while(fgets(line,sizeof line,stdin)){ line[strcspn(line,"\n")]=0; parse(line); if(!valid()) continue; nv++;
    int e=0; unsigned B=0; for(int v=0;v<n;v++){int d=__builtin_popcount(adj[v]); e+=d; if(d>=3) B|=1u<<v;} e/=2;
    if(e>maxe){maxe=e; strcpy(best,line);}
    int b=__builtin_popcount(B), c; if(b<=M-1) c=0; else { int ks=__builtin_popcount(core(B)); c = ks>=M+2?1: ks<=M-1?2: ks==M?3:-1; if(c<0){printf("kstar=M+1?? %s\n",line); continue;} }
    caseCnt[c]++; if(e>caseMax[c]){caseMax[c]=e; strcpy(caseEx[c],line);} }
  int h=M*(M-1)/2+n-M, need=h-(2*M-1-n);
  printf("M=%d n=%d valid=%ld max_e=%d h=%d  S'bound=%d %s | b<=M-1: %ld (max %d)  k*>=M+2: %ld (max %d)  k*<=M-1: %ld (max %d)  k*=M: %ld (max %d %s)\n",
    M,n,nv,maxe,h,need, maxe<=need?"OK":"FAILS", caseCnt[0],caseMax[0],caseCnt[1],caseMax[1],caseCnt[2],caseMax[2],caseCnt[3],caseMax[3],caseCnt[3]?caseEx[3]:"");
  return 0; }
