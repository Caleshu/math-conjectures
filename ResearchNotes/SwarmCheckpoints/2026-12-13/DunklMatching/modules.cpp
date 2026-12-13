// Construct exact arrays b_{j,q} from graph6. Output one graph per exact
// profile and its entries in order (j,q) with 0<=q<=j<=floor(n/2).
// Use parity only to prove saturation or full column rank; otherwise rank Q.
#define main bound_check_main
#include "certified.cpp"
#undef main
#include <set>
#include <array>
using Short=array<int,15>;
static set<Short> known;
static long long lowerPass;
static int cell(int j,int q){return j*(j+1)/2+q;}
int main(int argc,char**argv){
  frac=argc>=2?max(.005,min(.2,atof(argv[1]))):.03;
  bool all=argc>=3&&atoi(argv[2])!=0;
  char line[128];
  while(fgets(line,sizeof(line),stdin)){
    line[strcspn(line,"\r\n")]=0;if(!line[0])continue;
    if(!n){assert(2<=line[0]-63&&line[0]-63<=9);init(line[0]-63);prepare();}
    assert(n==line[0]-63);
    int labels[9];iota(labels,labels+n,0);int r=0;
    u64 g=0;
    for(int j=1,l=0;j<n;j++)for(int i=0;i<j;i++,l++)if((line[1+l/6]-63)>>(5-l%6)&1){
      g|=1ULL<<l;int a=labels[i],b=labels[j];
      if(a!=b){r++;for(int x=0;x<n;x++)if(labels[x]==a)labels[x]=b;}
    }
    Short z{};z[0]=1;z[1]=r;z[2]=n-1-r;
    for(int j=2;j<=n/2;j++){
      int previous=0,m=selectMatchings(j,line);
      for(int q=0;q<=j;q++){
        if(q==j){
          z[cell(j,q)]=dim[j]-previous;previous=dim[j];break;
        }
        if(q){
          for(int a=0;a<(int)cols[j].size();a++){
            if(__builtin_popcountll(cols[j][a].need&~g)==q){
              allowed[j][a>>6]|=1ULL<<(a&63);m++;
            }
          }
        }
        int cap=min(m,dim[j]);if(!cap)continue;
        int lo=getmod<false>(j,cap);int rank;
        if(lo==cap){rank=cap;lowerPass++;}
        else rank=exact(j);
        assert(rank>=previous&&rank>=lo&&rank<=cap);
        z[cell(j,q)]=rank-previous;previous=rank;
        if(rank==dim[j])break;
      }
      assert(previous==dim[j]);
    }
    bool first=known.insert(z).second;
    if(first||all){
      printf("%s",line);
      for(int i=0;i<cell(n/2+1,0);i++)printf(" %d",z[i]);puts("");
    }
    graphs++;if(graphs%32==0)pace();
    if(graphs%20000==0){fprintf(stderr,"n=%d graphs=%lld profiles=%zu Q=%lld cpu=%.3f wall=%.3f\n",n,graphs,known.size(),nrank,cpu(),wall());fflush(stdout);}
  }
  fprintf(stderr,"FINISHED n=%d graphs=%lld profiles=%zu parity=%lld Q=%lld gmp=%lld cpu=%.3f wall=%.3f\n",n,graphs,known.size(),lowerPass,nrank,ngmp,cpu(),wall());
  return 0;
}
