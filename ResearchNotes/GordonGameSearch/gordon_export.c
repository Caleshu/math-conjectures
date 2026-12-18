// Export exact winning strategy from a COPY of the solver's internal cache.
// cc -std=c11 -O3 -o gordon_export gordon_export.c
#define main solver_main
#include "gordon.c"
#undef main
static uint64_t *seen,nseen,nmask;
static FILE *out;
static uint64_t nrows, nleaves;
static int winning_parity; // zero is White to move
static int marked(uint64_t state){
  uint64_t j=hash(state)&nmask;
  uint64_t probes=0;
  while(seen[j] && seen[j]!=state){
    if(++probes>nmask){fputs("export dedup table full\n",stderr);exit(2);}
    j=(j+1)&nmask;
  }
  if(seen[j])return 1;
  seen[j]=state;
  if(++nseen*10>(nmask+1)*9){fputs("export dedup table over 90% full; increase export log bits\n",stderr);exit(2);}
  return 0;
}
static int traverse(uint32_t absolute,uint32_t used,unsigned now,unsigned depth){
  uint32_t a=now?rot(absolute,now):absolute;
  uint64_t id=(uint64_t)absolute|((uint64_t)used<<p)|((uint64_t)now<<(2*p));
  uint32_t can=mask & ~(a|used);
  if(marked(id))return 1;
  if(!can){if((int)(depth&1)==winning_parity)return 0;nleaves++;return 1;}
  if((int)(depth&1)==winning_parity){
    unsigned best=0,bestn=UINT32_MAX;
    for(uint32_t z=can;z;z&=z-1){
      unsigned d=lsb(z);uint32_t bit=UINT32_C(1)<<d;
      unsigned n=__builtin_popcount(mask & ~(rot(a|bit,d)|(used|bit)));
      if(n<bestn && !solve(rot(a|bit,d),used|bit,depth+1,0)){
        best=d;bestn=n;if(!n)break;
      }
      if(stopped)return 0;
    }
    if(!best){fprintf(stderr,"no strategy move at depth %u\n",depth);return 0;}
    unsigned nxt=(now+best)%p;nrows++;
    fprintf(out,"%" PRIu32 ",%" PRIu32 ",%u,%u\n",absolute,used,now,best);
    return traverse(absolute|(UINT32_C(1)<<nxt),used|(UINT32_C(1)<<best),nxt,depth+1);
  }
  for(uint32_t z=can;z;z&=z-1){unsigned d=lsb(z),nxt=(now+d)%p;if(!traverse(absolute|(UINT32_C(1)<<nxt),used|(UINT32_C(1)<<d),nxt,depth+1))return 0;}
  return 1;
}
int main(int argc,char **argv){
  if(argc!=7){fprintf(stderr,"usage: %s PRIME TABLE_BITS COPY_OF_CHECKPOINT|- AUTOS OUTPUT.csv SEEN_BITS\n",argv[0]);return 2;}
  int seenbits=atoi(argv[6]);
  if(atoi(argv[1])>29||seenbits<10||seenbits>30){fputs("invalid export size\n",stderr);return 2;}
  // Initialize exactly as the solver; replaying root is usually one cache hit.
  char *args[]={argv[0],argv[1],argv[2],argv[3],"0",argv[4],NULL};
  if(solver_main(6,args)||hdr->solve_result==0)return 2;
  winning_parity=hdr->solve_result==2?1:0;
  nmask=(UINT64_C(1)<<seenbits)-1;
  seen=calloc((size_t)nmask+1,sizeof(*seen));if(!seen)die("export dedup allocate");
  char *temp=malloc(strlen(argv[5])+32);if(!temp)die("temp name");
  sprintf(temp,"%s.writing",argv[5]);out=fopen(temp,"w");if(!out)die("strategy open");
  fputs("visited_mask,used_mask,current_residue,chosen_difference\n",out);
  int ok=winning_parity?traverse(3,2,1,1):traverse(1,0,0,0);
  if(fflush(out)||fsync(fileno(out))||fclose(out))die("strategy sync");
  if(!ok){fputs("strategy not proven; temporary CSV is incomplete\n",stderr);return 2;}
  if(rename(temp,argv[5]))die("strategy rename");
  printf("export p=%d winner=%s visited=%" PRIu64 " strategy_states=%" PRIu64 " leaves=%" PRIu64 "\n",p,winning_parity?"Black":"White",nseen,nrows,nleaves);
  return 0;
}

