// Diagnostic observations around the kT boundaries.
#include <vector>
#include <algorithm>
#include <iostream>
#include <string>
#include <ctime>
using namespace std;
int main(int argc,char **argv){
    int W=argc>1?atoi(argv[1]):32, H=argc>2?atoi(argv[2]):12, K=argc>3?atoi(argv[3]):2,start=argc>4?atoi(argv[4]):6,end=argc>5?atoi(argv[5]):13;
    vector<vector<string>> rows;
    for(int a=start;a<=end;a++){
        int h=1<<a,b=h-1,C=2*h,M=h+1,T=b*C-M,n=K*T+(W+2)*b+2*H+1;
        vector<unsigned char> f(n+C+T);auto *F=f.data()+T;
        F[0]=1;
        for(int i=1;i<n;i++)F[i]=(F[i-2]+F[i-M]+F[i-C]+F[i-T]==1);
        rows.emplace_back();
        for(int z=-W;z<=W;z++){
            string s;
            for(int t=-H;t<=H;t++)s.push_back(".#"[F[K*T+b*z+2*t]]);
            rows.back().push_back(s);
        }
        if(clock()>6*CLOCKS_PER_SEC)break;
    }
    for(int z=-W;z<=W;z++){
        cout<<z;
        for(auto &row:rows)cout<<" "<<row[z+W];
        cout<<"\n";
    }
    cerr<<"cpu "<<1.0*clock()/CLOCKS_PER_SEC<<"\n";
}
