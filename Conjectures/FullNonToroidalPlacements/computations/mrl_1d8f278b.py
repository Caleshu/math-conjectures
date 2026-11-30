# MathResearchLab experiment 1d8f278b-1c1b-48a1-b89f-7196bd8b9c6c
# Order 15 by two independent successor searches and a pruning comparison
# sha256(code) = 022ae2ad011e30d2a3521a6be292b4516f5339758cb02c9cd4f61f3547210920
# parameters: {"modes": ["A", "B", "A_pruned"], "start_orbit": 0, "end_orbit": -1, "wall_seconds": 112, "max_stored_neighbours": 30000000}
# environment: {"python": "3.13.5", "platform": "macOS-27.0-arm64-arm-64bit-Mach-O", "networkx": "3.7", "sympy": "1.14.0", "ortools": "9.15.6755", "numpy": "2.5.5", "pysat": null, "isolation": "macos-sandbox-exec(no-network,write-confined)+rlimits", "limits": {"wall_timeout_s": 120, "memory_mb": 2048, "memory_enforced": false, "cpu_seconds": 965, "max_file_mb": 200, "max_open_files": 256}, "interpreter": "/Users/andrewcaleshu/Documents/myProjects/math-conjectures/platform/backend/.venv/bin/python", "host": "local", "cwd_isolated": true}

import json, os, shutil, subprocess, time
from pathlib import Path
params = json.load(open(os.environ['MRL_PARAMS']))
started = time.monotonic()
source = r'''
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using U = uint64_t;
using Clock = chrono::steady_clock;
constexpr int N=15, ALL=(1<<N)-1;
using Masks=array<int,N>;
using Counts=array<U,N+1>;
Clock::time_point deadline;
unsigned ticks=0;
void poll(bool force=false){if((force || (++ticks&4095)==0) && Clock::now()>=deadline) throw runtime_error("TIME_LIMIT");}
int shiftrow(int r){return 4*(N-1-r);}
int val(U p,int r){return (p>>shiftrow(r))&15;}
int bit(int b){return __builtin_ctz((unsigned)b);}
void add(U& a,U b){if(numeric_limits<U>::max()-a<b) throw runtime_error("COUNT_OVERFLOW"); a+=b;}
pair<int,int> point(int r,int z,int g){if(g&4) swap(r,z); if(g&1) r=N-1-r; if(g&2) z=N-1-z; return {r,z};}
U image(U p,int g){U q=0; for(int r=0;r<N;r++){auto t=point(r,val(p,r),g); q|=U(t.second)<<shiftrow(t.first);} return q;}
vector<U> catalog;
struct Orbit{array<int,8> id; int size;};
vector<Orbit> orbits;
vector<int> owner,orientation;
int compose[8][8];
int lookup(U p){auto it=lower_bound(catalog.begin(),catalog.end(),p); if(it==catalog.end() || *it!=p) throw runtime_error("CATALOG_MISMATCH"); return int(it-catalog.begin());}
void index_catalog(){
 sort(catalog.begin(),catalog.end()); if(adjacent_find(catalog.begin(),catalog.end())!=catalog.end()) throw runtime_error("DUPLICATE_SLICE");
 owner.assign(catalog.size(),-1); orientation.resize(catalog.size());
 for(int g=0;g<8;g++) for(int h=0;h<8;h++){auto a=point(2,4,h); auto b=point(a.first,a.second,g); int j=0; while(j<8 && point(2,4,j)!=b) j++; if(j==8) throw runtime_error("GROUP"); compose[g][h]=j;}
 for(int i=0;i<(int)catalog.size();i++){if(owner[i]>=0) continue; poll(); Orbit o{}; int j=orbits.size(); for(int g=0;g<8;g++){int t=lookup(image(catalog[i],g)); o.id[g]=t; if(owner[t]<0){owner[t]=j; orientation[t]=g; o.size++;} else if(owner[t]!=j) throw runtime_error("ORBIT_OVERLAP");} orbits.push_back(o);}
}
// A generates the initial catalog in row order. Its successor search uses dynamic row order.
void catalogA(int row,int cols,int left,int right,U p,bool diag,bool anti){
 poll(); if(row==N){if(diag && anti) catalog.push_back(p); return;}
 int choices=ALL&~(cols|left|right); while(choices){int b=choices&-choices; choices-=b; int z=bit(b); catalogA(row+1,cols|b,((left|b)<<1)&ALL,(right|b)>>1,(p<<4)|z,diag||z==row,anti||z==N-1-row);}
}
// B places columns in order and maintains masks of row indices. Each emitted key is row-indexed.
template<class Emit> void columnsB(const Masks& domain,int z,int taken,int down,int up,U key,int flags,Emit& emit){
 poll(); if(z==N){if(flags==3) emit(key); return;} int open=domain[z]&~(taken|up|down);
 while(open){int b=open&-open; open-=b; int r=bit(b); int hits=(r==z?1:0)|(r+z==N-1?2:0); columnsB(domain,z+1,taken|b,((down|b)<<1)&ALL,(up|b)>>1,key|(U(z)<<shiftrow(r)),flags|hits,emit);}
}
array<U,N> pathkeys{},witness{}; bool found=false;
int directions_checked=0;
bool raw(const array<U,N>& p){
 array<array<int,3>,N*N> cells{}; int m=0;
 for(int x=0;x<N;x++) for(int y=0;y<N;y++){int z=val(p[x],y); if(z>=N) return false; cells[m++]={x,y,z};}
 int directions=0;
 for(int a=-1;a<=1;a++) for(int b=-1;b<=1;b++) for(int c=-1;c<=1;c++){
  int first=a?a:(b?b:c); if(first!=1) continue; directions++;
  for(int i=0;i<m;i++) for(int j=0;j<i;j++){int dx=cells[i][0]-cells[j][0],dy=cells[i][1]-cells[j][1],dz=cells[i][2]-cells[j][2]; int k=a?dx:(b?dy:dz); if(dx==k*a && dy==k*b && dz==k*c) return false;}
 } directions_checked=directions; return directions==13;
}
Counts localA{},localC{},totalA{},totalC{};
void record(int depth,int weight,bool central){add(localA[depth],weight); if(central) add(localC[depth],weight); if(depth==N && !found){if(!raw(pathkeys)) throw runtime_error("RAW_WITNESS_FAILURE"); witness=pathkeys; found=true;}}
Masks domains(int x,int prefix){Masks d; d.fill(ALL); for(int i=0;i<prefix;i++){int s=x-i; for(int r=0;r<N;r++){
 int zz=1<<val(pathkeys[i],r); if(r>=s) zz|=1<<val(pathkeys[i],r-s); if(r+s<N) zz|=1<<val(pathkeys[i],r+s); d[r]&=~(zz|(zz<<s)|(zz>>s));
 }} return d;}
bool pruning=false;
bool viable(int k){
 int pos[2*N-1]={},neg[2*N-1]={}; Masks seen{};
 for(int i=0;i<k;i++) for(int r=0;r<N;r++){int z=val(pathkeys[i],r); pos[r+z]++; neg[r-z+N-1]++; seen[r]|=1<<z;}
 for(int t=0;t<2*N-1;t++){int L=N-abs(N-1-t); if(pos[t]>L || neg[t]>L || pos[t]+N-k<L || neg[t]+N-k<L) return false;}
 for(int x=k;x<N;x++){Masks d=domains(x,k); for(int r=0;r<N;r++) seen[r]|=d[r];}
 return all_of(seen.begin(),seen.end(),[](int v){return v==ALL;});
}
void extendA(int k,int weight,bool central);
void rowsA(const Masks& d,int remaining,int used,unsigned minus,unsigned plus,U p,int hits,int k,int weight,bool central){
 poll(); if(!remaining){if(hits!=3) return; pathkeys[k]=p; extendA(k+1,weight,central && image(p,3)==p); return;}
 int best=99,rbest=0,choices=0;
 for(int rem=remaining;rem;rem&=rem-1){int r=bit(rem); int avail=d[r]&~(used|(minus>>(N-1-r))|(plus>>r)); int count=__builtin_popcount((unsigned)avail); if(!count) return; if(count<best){best=count; rbest=r; choices=avail;}}
 int r=rbest; while(choices){int b=choices&-choices; choices-=b; int z=bit(b); rowsA(d,remaining^(1<<r),used|b,minus|(unsigned(b)<<(N-1-r)),plus|(unsigned(b)<<r),p|(U(z)<<shiftrow(r)),hits|(r==z?1:0)|(r+z==N-1?2:0),k,weight,central);}
}
void extendA(int k,int weight,bool central){if(pruning && !viable(k)) return; record(k,weight,central); if(k==N) return; Masks d=domains(k,k); rowsA(d,ALL,0,0,0,0,0,k,weight,central);}
// Each stored adjacency list is the complete labelled list of a representative.
vector<vector<int>> adj; vector<unsigned char> ready; size_t entries=0,edge_limit=0; int built=0;
void make_edges(int o){if(ready[o]) return; Masks dom; dom.fill(ALL); U p=catalog[orbits[o].id[0]];
 for(int y=0;y<N;y++) for(int z=max(0,val(p,y)-1);z<=min(N-1,val(p,y)+1);z++) for(int r=max(0,y-1);r<=min(N-1,y+1);r++) dom[z]&=~(1<<r);
 vector<int> list; auto emit=[&](U q){if(entries+list.size()>=edge_limit) throw runtime_error("EDGE_STORAGE_LIMIT"); list.push_back(lookup(q));}; columnsB(dom,0,0,0,0,0,0,emit); entries+=list.size(); adj[o]=move(list); ready[o]=1; built++;}
bool pair_ok(U p,U q,int s){for(int r=0;r<N;r++) for(int t=r-s;t<=r+s;t+=s){if(t<0 || t>=N) continue; int dz=abs(val(p,r)-val(q,t)); if(!dz || dz==s) return false;} return true;}
void walkB(int last,int k,bool central){poll(); record(k,1,central); if(k==N) return; int o=owner[last],g=orientation[last]; make_edges(o);
 for(int v:adj[o]){int id=orbits[owner[v]].id[compose[g][orientation[v]]]; U q=catalog[id]; bool ok=true; for(int i=k-2;i>=0;i--) if(!pair_ok(pathkeys[i],q,k-i)){ok=false; break;} if(ok){pathkeys[k]=q; walkB(id,k+1,central && orbits[owner[id]].id[3]==orbits[owner[id]].id[0]);}}
}
void printcounts(const Counts& a){cout<<'['; for(int k=1;k<=N;k++){if(k>1) cout<<','; cout<<a[k];} cout<<']';}
int main(int argc,char** argv){
 string mode=argv[1],stage="catalog",stop="DONE"; int lo=stoi(argv[2]),requested=stoi(argv[3]),next=lo,hi=lo; double sec=stod(argv[4]); edge_limit=stoull(argv[5]); auto start=Clock::now(); deadline=start+chrono::milliseconds((long long)(sec*1000)); bool indexed=false; bool graph=mode=="B" || mode=="B_lazy"; pruning=mode=="A_pruned";
 try{
  if(graph){Masks dom; dom.fill(ALL); auto store=[](U q){catalog.push_back(q);}; columnsB(dom,0,0,0,0,0,0,store);} else catalogA(0,0,0,0,0,false,false);
  stage="orbit_index"; index_catalog(); indexed=true; hi=requested<0?(int)orbits.size():min((int)orbits.size(),requested); if(lo>hi) throw runtime_error("INVALID_INTERVAL");
  // Exercise both conflicting and nonconflicting raw cell sets, even on a negative search.
  array<U,N> bad{}; if(raw(bad)) throw runtime_error("RAW_SANITY");
  U sample=catalog[orbits[lo<hi?lo:0].id[0]]; pathkeys[0]=sample;
  for(int s=1;s<N;s++){Masks d=domains(s,1); for(int j=0;j<16;j++){U q=catalog[(size_t(j)*7919)%catalog.size()]; bool ok=true; for(int r=0;r<N;r++) ok=ok && (d[r]&(1<<val(q,r))); if(ok!=pair_ok(sample,q,s)) throw runtime_error("DISTANCE_SANITY");}}
  if(graph){adj.resize(orbits.size()); ready.resize(orbits.size()); if(mode=="B"){stage="full_G1"; for(int o=0;o<(int)orbits.size();o++) make_edges(o);}}
  stage="prefixes";
  for(;next<hi;next++){poll(true); localA={}; localC={}; auto& o=orbits[next]; bool c=o.id[3]==o.id[0];
   if(graph){for(int g=0;g<8;g++){int id=o.id[g]; if(find(o.id.begin(),o.id.begin()+g,id)!=o.id.begin()+g) continue; pathkeys[0]=catalog[id]; walkB(id,1,c);}}
   else{pathkeys[0]=catalog[o.id[0]]; extendA(1,o.size,c);}
   Counts ta=totalA,tc=totalC; for(int k=1;k<=N;k++){add(ta[k],localA[k]); add(tc[k],localC[k]);} totalA=ta; totalC=tc;
  }
 }catch(const exception& e){stop=e.what();}
 bool done=indexed && lo==0 && next==(int)orbits.size() && stop=="DONE"; bool valid=stop=="DONE" || stop=="TIME_LIMIT" || stop=="EDGE_STORAGE_LIMIT" || stop=="std::bad_alloc";
 cout<<"{\"status\":\""<<(!valid?"ERROR":found?"FEASIBLE":done?"INFEASIBLE":"UNKNOWN")<<"\",\"stop\":\""<<stop<<"\",\"stage\":\""<<stage<<"\",\"seconds\":"<<chrono::duration<double>(Clock::now()-start).count()<<",\"whole_search_complete\":"<<(done?"true":"false")<<",\"completed_orbit_interval\":["<<lo<<','<<next<<"],\"adjacency_lists_completed\":"<<built<<",\"stored_neighbour_ids\":"<<entries;
 if(indexed){int hist[9]={}; U c1=0; for(auto& o:orbits){hist[o.size]++; if(o.id[0]==o.id[3]) c1+=o.size;} cout<<",\"R\":"<<catalog.size()<<",\"number_of_orbits\":"<<orbits.size()<<",\"orbit_histogram_by_size_0_to_8\":["; for(int j=0;j<=8;j++){if(j) cout<<',';cout<<hist[j];} cout<<"],\"C1_catalog\":"<<c1<<",\"C1_prediction_matches\":"<<(c1==1240?"true":"false");}
 bool congr=true; for(int k=1;k<=N;k++) congr=congr && totalA[k]%4==0 && totalA[k]%8==totalC[k]%8;
 cout<<",\"interval_A\":"; printcounts(totalA); cout<<",\"interval_C\":"; printcounts(totalC); cout<<",\"interval_congruences\":"<<(congr?"true":"false")<<",\"F\":"; if(done) cout<<totalA[N]; else cout<<"null";
 if(found){cout<<",\"raw_direction_classes_checked\":"<<directions_checked<<",\"h\":["; for(int x=0;x<N;x++){if(x) cout<<','; cout<<'['; for(int y=0;y<N;y++){if(y) cout<<','; cout<<val(witness[x],y);} cout<<']';} cout<<']';} cout<<"}\n";
}
'''
def write(data):
    Path('result.json').write_text(json.dumps(data))

report = {'summary':'Order-15 interval counts. Only completed root orbits enter the profiles.', 'n':15, 'runs':{}}
write(report)
try:
    cc = next((p for name in ('c++','g++','clang++') if (p := shutil.which(name))), None)
    if cc is None:
        raise RuntimeError('Native C++ compiler unavailable')
    Path('queens15.cpp').write_text(source)
    env = dict(os.environ, TMPDIR=os.getcwd(), TMP=os.getcwd(), TEMP=os.getcwd())
    subprocess.run([cc,'-O3','-DNDEBUG','-std=c++17','queens15.cpp','-o','queens15'], env=env, check=True, timeout=22, capture_output=True)
    modes = params.get('modes',['A','B','A_pruned'])
    end = started + min(float(params.get('wall_seconds',112)),113)
    lo,hi = int(params.get('start_orbit',0)),int(params.get('end_orbit',-1))
    assert lo >= 0 and (hi == -1 or hi >= lo)
    for i,mode in enumerate(modes):
        assert mode in ('A','B','B_lazy','A_pruned') and mode not in report['runs']
        seconds = (end-time.monotonic())/(len(modes)-i)-1.5
        if seconds <= 0:
            report['runs'][mode]={'status':'UNKNOWN','stop':'NO_TIME'}
            continue
        args = ['./queens15',mode,str(lo),str(hi),str(seconds),str(int(params.get('max_stored_neighbours',30000000)))]
        try:
            child = subprocess.run(args, capture_output=True, text=True, timeout=seconds+1.25)
            if child.returncode:
                report['runs'][mode]={'status':'UNKNOWN','exit_code':child.returncode,'stderr':child.stderr[-400:]}
            else:
                report['runs'][mode]=json.loads(child.stdout)
        except subprocess.TimeoutExpired:
            report['runs'][mode]={'status':'UNKNOWN','stop':'OUTER_TIME_LIMIT'}
        write(report)
    runs=report['runs']
    b=runs.get('B',runs.get('B_lazy',{}))
    a=runs.get('A',{})
    if 'interval_A' in a and 'interval_A' in b and a['completed_orbit_interval']==b['completed_orbit_interval']:
        report['same_interval_A_B_agree']=all(a.get(k)==b.get(k) for k in ('R','C1_catalog','orbit_histogram_by_size_0_to_8','interval_A','interval_C'))
    pruned=runs.get('A_pruned',{})
    if 'interval_A' in a and 'interval_A' in pruned and a['completed_orbit_interval']==pruned['completed_orbit_interval']:
        report['same_interval_pruning_preserves_F']=a['interval_A'][-1]==pruned['interval_A'][-1]
    report['cross_checked_whole_decision']=bool(a.get('whole_search_complete') and b.get('whole_search_complete') and report.get('same_interval_A_B_agree'))
except Exception as e:
    report['error']=str(e)
report['wall_seconds']=time.monotonic()-started
write(report)