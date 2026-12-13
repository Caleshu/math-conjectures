// Douglas-Rachford local moment SDP exploration. Apple Accelerate.
// Matrix rows from flags.py. Bounds printed here are floating point diagnostics.
#define ACCELERATE_NEW_LAPACK
#include <Accelerate/Accelerate.h>
#include <algorithm>
#include <cassert>
#include <cmath>
#include <ctime>
#include <iomanip>
#include <iostream>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using Vec=vector<double>;
struct Block{
    int n,off;
    Vec A,temp,eig,work;
    Block(int x,int y):n(x),off(y),A(n*n),temp(n*n),eig(n),work(n*n+96*n+100){}
    void project(const Vec &X,Vec &P){
        if(n==1){P[off]=max(0.,X[off]);return;}
        int k=off;
        const double r=M_SQRT1_2;
        for(int i=0;i<n;i++)for(int j=0;j<=i;j++)A[i+n*j]=X[k++]*(j==i?1.:r);
        int info=0,lwork=work.size();
        dsyev_("V","L",&n,A.data(),&n,eig.data(),work.data(),&lwork,&info);
        if(info)throw runtime_error("eig failure");
        int h=0;
        while(h<n&&eig[h]<=0)h++;
        if(h==n){fill(P.begin()+off,P.begin()+k,0);return;}
        if(h==0){copy(X.begin()+off,X.begin()+k,P.begin()+off);return;}
        for(int j=h;j<n;j++)for(int i=0;i<n;i++)temp[i+n*j]=A[i+n*j]*eig[j];
        cblas_dgemm(CblasColMajor,CblasNoTrans,CblasTrans,n,n,n-h,1.,temp.data()+h*n,n,A.data()+h*n,n,0.,work.data(),n);
        k=off;
        for(int i=0;i<n;i++)for(int j=0;j<=i;j++)P[k++]=work[i+n*j]*(i==j?1.:M_SQRT2);
    }
};
struct Data {
    int n,d,m;
    Vec c,gram;
    vector<Block> blocks;
    vector<vector<pair<int,double>>> A;
    Data(){
        int b;
        cin>>n>>b;
        if(!cin||n<2||n>4000)throw runtime_error("input");
        c.resize(n);for(auto &v:c)cin>>v;
        for(int z=0;z<b;z++){
            int h;cin>>h;
            blocks.emplace_back(h,int(A.size()));
            for(int i=0;i<h;i++)for(int j=0;j<=i;j++){
                int cnt;cin>>cnt;A.emplace_back();
                for(int s=0;s<cnt;s++){
                    int p;double w;cin>>p>>w;
                    if(!cin||p<0||p>=n)throw runtime_error("row");
                    A.back().emplace_back(p,w*(i==j?1.:M_SQRT2));
                }
            }
        }
        m=A.size();d=n-1;
        gram.resize(d*d);
        for(auto &row:A)for(auto [u,x]:row)if(u)for(auto[v,y]:row)if(v)
            gram[(u-1)+d*(v-1)]+=x*y;
        int info;
        dpotrf_("L",&d,gram.data(),&d,&info);
        if(info)throw runtime_error("Cholesky failure");
    }
    void mult(const Vec &v,Vec &X)const{
        for(int i=0;i<m;i++){
            double a=0;
            for(auto [u,x]:A[i])a+=v[u]*x;
            X[i]=a;
        }
    }
    void trans(const Vec &X,Vec &v)const{
        fill(v.begin(),v.end(),0);
        for(int i=0;i<m;i++)for(auto [u,x]:A[i])v[u]+=X[i]*x;
    }
    void solve(Vec &v){
        int info,l=1;
        dpotrs_("L",&d,&l,gram.data(),&d,v.data()+1,&d,&info);
        if(info)throw runtime_error("backsolve");
    }
};
int main(int argc,char**argv){
    int steps=argc>1?atoi(argv[1]):2000;
    double tau=argc>2?atof(argv[2]):.1;
    double relax=argc>3?atof(argv[3]):1.6;
    int output=argc>4?atoi(argv[4]):0;
    int memory=argc>5?atoi(argv[5]):0;
    double margin=argc>6?atof(argv[6]):0.;
    Data D;
    Vec X(D.m),P(D.m),G(D.m),v(D.n),w(D.m),z(D.n),e0(D.n),a0(D.m);
    e0[0]=1;D.mult(e0,a0);
    vector<Vec> dX(memory,Vec(D.m)),dF(memory,Vec(D.m));
    Vec pX(D.m),pF(D.m),F(D.m);
    int used=0,pos=0;
    double previous=0;
    auto dot=[&](const Vec &x,const Vec &y){return cblas_ddot(D.m,x.data(),1,y.data(),1);};
    auto accum=[&](double f,const Vec &a,Vec&b){cblas_daxpy(D.m,f,a.data(),1,b.data(),1);};
    for(int t=1;t<=steps;t++){
        for(auto &B:D.blocks) {
            for(int i=0;i<B.n;i++)X[B.off+i*(i+1)/2+i]-=margin;
            B.project(X,P);
            for(int i=0;i<B.n;i++){
                X[B.off+i*(i+1)/2+i]+=margin;
                P[B.off+i*(i+1)/2+i]+=margin;
            }
        }
        for(int i=0;i<D.m;i++)G[i]=2*P[i]-X[i]-tau*a0[i];
        D.trans(G,v);v[0]=0;
        for(int i=1;i<D.n;i++)v[i]+=D.c[i];
        D.solve(v);
        D.mult(v,w);
        double r=0;
        for(int i=0;i<D.m;i++){
            double diff=G[i]-w[i]-P[i];
            r+=diff*diff;
            F[i]=relax*diff;
        }
        if(memory&&t>1){
            if(r>previous*2.1){used=0;pos=0;}
            else {
             for(int i=0;i<D.m;i++){dX[pos][i]=X[i]-pX[i];dF[pos][i]=F[i]-pF[i];}
             pos=(pos+1)%memory;used=min(used+1,memory);
            }
        }
        if(memory){pX=X;pF=F;previous=r;}
        accum(1,F,X);
        if(used&&t>30){
            Vec L(used*used),b(used);
            for(int i=0;i<used;i++){
                b[i]=dot(F,dF[i]);
                for(int j=0;j<=i;j++)L[i+j*used]=dot(dF[i],dF[j]);
                L[i+i*used]+=r*1e-11+1e-35;
            }
            int info,one=1;
            dposv_("L",&used,&one,L.data(),&used,b.data(),&used,&info);
            if(!info)for(int i=0;i<used;i++) {
                accum(-b[i],dX[i],X);
                accum(-b[i],dF[i],X);
            }
        }
        if(t==steps||t==10||t==50||t==100||t==500||t%1000==0) {
            D.trans(P,z);
            double dual=z[0]+D.c[0],primal=D.c[0],res=0;
            for(int i=1;i<D.n;i++){
                res+=max(0.,D.c[i]+z[i]);
                primal+=v[i]*D.c[i]/tau;
            }
            cerr<<setprecision(11)<<"step="<<t<<" p="<<primal<<" d="<<dual<<" corr="<<res
                <<" delta="<<sqrt(r)<<" cpu="<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
    }
    cout<<setprecision(17);
    if(output==1){cout<<1<<endl;for(int i=1;i<D.n;i++)cout<<v[i]/tau<<endl;}
    if(output==2)for(double z:P)cout<<z<<'\n';
    if(output==3)for(int j=0;j<30;j+=2)cout<<j/2<<" "<<P[j]-P[j+1]<<'\n';
}
