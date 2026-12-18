// Exact cyclic Gordon game; C11 / POSIX. Checkpoint stores full state, not hash fingerprints.
#define _POSIX_C_SOURCE 200809L
#include <sys/mman.h>
#include <sys/file.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <signal.h>
#include <stdint.h>
#include <inttypes.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
#include <errno.h>
static uint32_t mask; static int p, lg, capsec, autos=2, order=1;
static const uint64_t LOW=(UINT64_C(1)<<62)-1, VAC=0;
static uint64_t *tab, nslot, nbucket, calls, hits, stores;
static time_t began, last;
static volatile sig_atomic_t stopped;
static unsigned char prefix[32], active[32], paused[32], resume_path[32], invs[32];
static int paused_depth, resume_depth;
static unsigned prelen;
struct header { uint64_t magic, modulus, bits, started, solve_result, runs, canonical_mode, root_state, move_order, depth;
unsigned char trail[32]; };
static struct header *hdr;
static unsigned char *mapped; static size_t nbytes;
static int fd=-1; 
static void die(const char *s){perror(s);exit(2);}
static void stop(int s){(void)s;stopped=1;}
static uint32_t rot(uint32_t x,unsigned d){return ((x>>d)|(x<<(p-d)))&mask;}
static inline unsigned lsb(uint32_t x){return __builtin_ctz(x);}
static int prime(int x){if(x<3||x>31||!(x&1))return 0;for(int j=3;j*j<=x;j+=2)if(x%j==0)return 0;return 1;}
static uint64_t hash(uint64_t x){x^=x>>30;x*=UINT64_C(0xbf58476d1ce4e5b9);x^=x>>27;x*=UINT64_C(0x94d049bb133111eb);return x^(x>>31);}
static uint32_t scale1[31][4][256];
static inline uint32_t scale(uint32_t x,unsigned a){return scale1[a][0][x&255]|scale1[a][1][(x>>8)&255]|scale1[a][2][(x>>16)&255]|scale1[a][3][x>>24];}
static inline uint64_t key(uint32_t a,uint32_t b){
  uint64_t k=((uint64_t)b<<p)|a;
  if(autos==1)return k;
  uint32_t bn=scale(b,p-1),an=scale(a,p-1); uint64_t h=((uint64_t)bn<<p)|an;
  if(h<k)k=h;
  if(autos==3){
    // Canonical by lex minimum: first non-identity set bit of smaller D must be 1.
    uint32_t z=b; if(!z)return k; k=UINT64_MAX;
    for(;z;z&=z-1){
      unsigned i=lsb(z),u=invs[i];
      uint64_t h=((uint64_t)scale(b,u)<<p)|scale(a,u);if(h<k)k=h;
    }
  }
  return k;
}
static void checkpoint(int async){
  if(fd<0)return;
  if(msync(mapped,nbytes,async?MS_ASYNC:MS_SYNC))die("msync");
  if(!async && fdatasync(fd))die("fdatasync");
}
// return -1 paused; 0 losing for player to move; 1 winning.
static int solve(uint32_t a,uint32_t b, int depth, int following_resume){
  ++calls;
  if(!(calls&UINT64_C(0xfffff))){
    time_t now=time(0);
    if(now-last>=15){
      fprintf(stderr,"p=%d elapsed=%lld calls=%" PRIu64 " hits=%" PRIu64 " stored=%" PRIu64 "\n",p,(long long)(now-began),calls,hits,stores);
      last=now;checkpoint(1);
    }
    if(capsec && now-began>=capsec)stopped=1;
  }
  if(stopped){paused_depth=depth;memcpy(paused,active,(size_t)depth);return -1;}
  uint32_t can=mask & ~(a|b);
  if(!can)return 0;
  uint64_t k=key(a,b),h=hash(k); uint64_t *bucket=tab+((h&(nbucket-1))<<2);
  for(unsigned i=0;i<4;i++){uint64_t e=bucket[i];if(e && (e&LOW)==k){hits++;return (int)(e>>62)-1;}}
  unsigned dirs[31], priorities[31], count=0;
  for(uint32_t z=can;z;z&=z-1){
    unsigned d=lsb(z); uint32_t bit=UINT32_C(1)<<d, aa=rot(a|bit,d), bb=b|bit;
    unsigned n=__builtin_popcount(mask & ~(aa|bb));
    if(!n){dirs[0]=d;count=1;goto found;}
    unsigned pri= order ? n : d;
    unsigned q=count++;while(q && pri<priorities[q-1]){dirs[q]=dirs[q-1];priorities[q]=priorities[q-1];q--;}dirs[q]=d;priorities[q]=pri;
  }
  unsigned from=0;
  if(following_resume && depth<resume_depth){
    while(from<count && dirs[from]!=resume_path[depth])from++;
    if(from==count){fputs("checkpoint frontier does not match legal order\n",stderr);exit(2);}
  }
  for(unsigned i=from;i<count;i++){
    unsigned d=dirs[i];uint32_t bit=UINT32_C(1)<<d;
    active[depth]=(unsigned char)d;
    int value=solve(rot(a|bit,d),b|bit,depth+1,following_resume && depth<resume_depth && i==from);
    if(value<0)return -1;
    if(!value){dirs[0]=d;goto found;}
  }
  // One exact key/result pair per atomic 64-bit table word. Replacement is safe.
  {
    unsigned i=0;for(;i<4&&bucket[i];i++);if(i==4)i=(h>>32)&3;
    bucket[i]=k|(UINT64_C(1)<<62);stores++;
    return 0;
  }
found:
  {
    unsigned i=0;for(;i<4&&bucket[i];i++);if(i==4)i=(h>>32)&3;
    bucket[i]=k|(UINT64_C(2)<<62);stores++;
    return 1;
  }
}
int main(int argc,char **argv){
  if(argc<4){fprintf(stderr,"usage: %s PRIME TABLE_BITS CHECKPOINT|- [seconds] [scale:1,2,3] [comma-separated extra steps] [order:0,1]\n",argv[0]); return 2;}
  p=atoi(argv[1]);lg=atoi(argv[2]);capsec=argc>4?atoi(argv[4]):0;autos=argc>5?atoi(argv[5]):2;order=argc>7?atoi(argv[7]):1;
  if(!prime(p)||lg<10||lg>30||capsec<0||autos<1||autos>3||order<0||order>1){fputs("invalid args\n",stderr);return 2;}
  if(argc>6 && *argv[6]){
    char *e,*s=argv[6];
    while(*s){long z=strtol(s,&e,10);if(e==s||z<1||z>=p||prelen>=31||(*e&&*e!=',')){fputs("invalid step list\n",stderr);return 2;}prefix[prelen++]=z;if(!*e)break;s=e+1;if(!*s){fputs("trailing comma\n",stderr);return 2;}}
  }
  mask=(UINT32_C(1)<<p)-1u;nslot=UINT64_C(1)<<lg;nbucket=nslot/4;nbytes=4096+8*nslot;
  if(strcmp(argv[3],"-")){
    fd=open(argv[3],O_CREAT|O_RDWR,0600);if(fd<0)die("checkpoint open");
    if(flock(fd,LOCK_EX|LOCK_NB))die("checkpoint already in use");
    struct stat f;if(fstat(fd,&f))die("stat checkpoint");
    if(!f.st_size){if(ftruncate(fd,nbytes))die("size checkpoint");}
    else if(f.st_size!=(off_t)nbytes){fputs("incompatible checkpoint length\n",stderr);return 2;}
    mapped=mmap(NULL,nbytes,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0);if(mapped==MAP_FAILED)die("map checkpoint");
  } else { mapped=calloc(1,nbytes);if(!mapped)die("memory"); }
  hdr=(void *)mapped;tab=(void *)(mapped+4096);
  uint64_t magic=UINT64_C(0x474f52444f4e3033);
  if(!hdr->magic){*hdr=(struct header){magic,p,lg,time(0),0,0,autos,0,0,0,{0}};}
  else if(hdr->magic!=magic||hdr->modulus!=(unsigned)p||hdr->bits!=(unsigned)lg||hdr->canonical_mode!=(unsigned)autos){fputs("incompatible checkpoint header\n",stderr);return 2;}
  ++hdr->runs;
  for(int a=1;a<p;a++){int u=1;while((a*u)%p!=1)u++;invs[a]=u;}
  for(int a=1;a<p;a++)for(int q=0;q<4;q++)for(int v=0;v<256;v++)for(int b=0;b<8&&q*8+b<p;b++)if(v&(1<<b))scale1[a][q][v]|=UINT32_C(1)<<(((q*8+b)*a)%p);
  signal(SIGINT,stop);signal(SIGTERM,stop);signal(SIGUSR1,stop);
  began=last=time(0);
  uint32_t a=1|(UINT32_C(1)<<(p-1)),b=2;int depth=1;
  for(unsigned i=0;i<prelen;i++){unsigned z=prefix[i];uint32_t bit=UINT32_C(1)<<z;if((a|b)&bit){fputs("illegal extra step\n",stderr);return 2;}a=rot(a|bit,z);b|=bit;depth++;}
  uint64_t root_state=(((uint64_t)b<<p)|a);
  if(hdr->move_order==(unsigned)order && hdr->root_state==root_state && hdr->depth>= (unsigned)depth && hdr->depth<=31){
    resume_depth=(int)hdr->depth;memcpy(resume_path,hdr->trail,sizeof(resume_path));
    memcpy(active,resume_path,(size_t)depth);
    fprintf(stderr,"resumed frontier depth %d; checkpoint run %" PRIu64 "\n",resume_depth,hdr->runs);
  }
  int res=solve(a,b,depth,resume_depth>depth);
  if(res<0){hdr->root_state=root_state;hdr->move_order=order;hdr->depth=paused_depth;memcpy(hdr->trail,paused,sizeof(paused));}
  else {hdr->depth=0;if(!prelen)hdr->solve_result=res+1;}
  checkpoint(0);
  printf("p=%d depth=%d state=%s full_winner=%s calls=%" PRIu64 " hits=%" PRIu64 " stored=%" PRIu64 " seconds=%lld\n",p,depth,res<0?"paused":res?"win":"loss",res<0||prelen?"not-evaluated":res?"Black":"White",calls,hits,stores,(long long)(time(0)-began));
  return res<0?75:0;
}

