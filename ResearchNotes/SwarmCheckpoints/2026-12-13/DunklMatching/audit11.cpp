#define AUDIT_MAIN
#include "batch11.cpp"

long long audits=0,dt=0;
void auditgroup(vector<Record>&q){
  if(q.empty())return;
  char parent[16];strcpy(parent,q[0].code);
  parent[8]=63+((parent[8]-63)|7);parent[9]=126;parent[10]=95;
  sort(q.begin(),q.end());
  scan<3>(parent,q,101);scan<4>(parent,q,129);count5(parent);
  for(auto &r:q) {
    audits++;
    decode(r.code);assert(comp(2047)==1);
    bool rational=audits%77==1;
    if(rational)dt++;
    int H[6]={1,10};
    for(int k=2;k<=5;k++) {
      int m=selectMatchings(k,r.code);
      if(k>=3)assert(m==nmatches(k,r.a));
      if(k==3||k==4){
        int rank=getmod<true>(k,dim[k]);
        assert(r.lb[k]==min(rank,(k==3?101:129)));
      }
      if(rational){
        int rank=H[k]=exact(k);
        if(k==2)assert(rank<=upper2());
        if(k==3||k==4)assert(rank>=r.lb[k]);
        assert(rank<=m&&rank<=upper(2047,k));
        assert(rank*dim[k-1]<=H[k-1]*dim[k]);
      }
    }
    if(rational)for(int k=1;k<5;k++)assert(k*(10-k)*H[k]*H[k]>=(k+1)*(11-k)*H[k-1]*H[k+1]);
    if(audits%128==0)pace();
  }
  q.clear();
}
int main(){
  frac=.065;
  initialize();for(int i=0;i<1024;i++)mtable[i]=revbit(i);
  char line[256];vector<Record> q;
  while(fgets(line,sizeof(line),stdin)){
    line[strcspn(line,"\r\n")]=0;
    if(!line[0])continue;
    assert(strlen(line)==11&&line[0]=='J');
    if(!q.empty()&&(memcmp(q[0].code,line,8)||((q[0].code[8]-63)^(line[8]-63))>>3))auditgroup(q);
    Record r{};strcpy(r.code,line);r.a=mask10(line);q.push_back(r);
    if(q.size()>1024)auditgroup(q);
  }
  auditgroup(q);printf("AUDITED %lld graphs, %lld full rational vectors, CPU %.3f, wall %.3f\n",audits,dt,cpu(),wall());
}
