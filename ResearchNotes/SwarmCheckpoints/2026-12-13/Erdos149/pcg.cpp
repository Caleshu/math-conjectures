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


struct Cell{int j;double x;};
struct Row {
    vector<Cell> a;double factor=1;
};
struct Data{
    int n,m,free,d;
    vector<Block> blocks;vector<int> face,heavy;
    vector<Row> A;
    Vec c,L,B,base;
    Data(int threshold,double ss){
        int b;
        cin>>n>>b>>free;
        if(!cin||n<2||n>40000)throw runtime_error("input");
        c.resize(n);face.resize(n);for(auto &v:c)cin>>v;
        for(auto &i:face)cin>>i;
        m=0;Vec norm(n),lambda(n);
        vector<int> sl;
        for(int z=0;z<b;z++){
            int h;cin>>h;
            blocks.emplace_back(h,m);
            for(int i=0;i<h;i++)for(int j=0;j<=i;j++){
                int cnt;cin>>cnt;
                A.emplace_back();auto&row=A.back().a;row.reserve(cnt);
                bool big=m<free||cnt>=threshold;
                if(big)heavy.push_back(m);
                for(int s=0;s<cnt;s++){
                    int p;double w;cin>>p>>w;
                    if(!cin||p<0||p>=n)throw runtime_error("row");
                    if(!p)continue;
                    w*=i==j?1.:M_SQRT2;
                    row.push_back({p,w});
                    if(!big)norm[p]+=w*w;
                }
                if(h==1&&z>=free&&row.size()==1&&row[0].x==1)sl.push_back(m);
                m++;
            }
        }
        for(int i:sl){
            int j=A[i].a[0].j;
            A[i].factor=A[i].a[0].x=max(1.,ss*sqrt(norm[j]));
            norm[j]+=A[i].factor*A[i].factor-1;
        }
        for(int j=1;j<n;j++){
            if(!norm[j])throw runtime_error("zero row");
            norm[j]=1./sqrt(norm[j]);c[j]*=norm[j];
        }
        for(auto &row:A)for(auto &t:row.a)t.x*=norm[t.j];
        d=heavy.size();B.resize(d);L.resize(d*d);
        vector<vector<Cell>> cols(n);
        for(int i=0;i<d;i++){
            for(auto [j,x]:A[heavy[i]].a)cols[j].push_back({i,x});
            L[i+i*d]=1.;
        }
        for(auto &col:cols)for(auto [i,x]:col)for(auto[j,y]:col)L[i+d*j]+=x*y;
        int info;
        dpotrf_("L",&d,L.data(),&d,&info);
        if(info)throw runtime_error("deflate");
        cerr<<"system "<<n<<" cols "<<m<<" rows "<<d<<" heavy cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    void precondition(const Vec &q,Vec &v){
        for(int i=0;i<d;i++){
            double z=0;
            for(auto[j,x]:A[heavy[i]].a)z+=q[j]*x;
            B[i]=z;
        }
        int l=1,info;
        dpotrs_("L",&d,&l,L.data(),&d,B.data(),&d,&info);
        if(info)throw runtime_error("preconditioner");
        v=q;
        for(int i=0;i<d;i++){
            double z=B[i];
            for(auto[j,x]:A[heavy[i]].a)v[j]-=z*x;
        }
    }
    void gram(const Vec &q,Vec &v){
        fill(v.begin(),v.end(),0.);
        for(auto &row:A){
            double s=0;
            for(auto [j,x]:row.a)s+=x*q[j];
            for(auto [j,x]:row.a)v[j]+=x*s;
        }
    }
    void mult(const Vec &q,Vec &v){
        for(int i=0;i<m;i++){
            double z=0;
            for(auto[j,x]:A[i].a)z+=q[j]*x;
            v[i]=z;
        }
    }
    void trans(const Vec &q,Vec &v){
        v=c;v[0]=0;
        for(int i=0;i<m;i++){
            double z=q[i];
            for(auto[j,x]:A[i].a)v[j]+=z*x;
        }
    }
    void stats(const Vec&P) {
        Vec v(n); trans(P,v);
        double a=0,b=0,c1=0;
        for(int j=1;j<n;j++){
            double w=v[j];if(!face[j]&&w<=0)continue;
            a+=abs(w);b=max(b,abs(w));
            if(face[j])c1+=abs(w);
        }
        cerr<<" abs="<<a<<" max="<<b<<" face="<<c1;
    }
};
int main(int argc,char**argv){
    ios_base::sync_with_stdio(false);cin.tie(nullptr);
    int steps=argc>1?atoi(argv[1]):200;
    int threshold=argc>2?atoi(argv[2]):400;
    int sweeps=argc>3?atoi(argv[3]):3;
    double ss=argc>4?atof(argv[4]):.5;
    int output=argc>5?atoi(argv[5]):0;
    double margin=argc>6?atof(argv[6]):1e-9;
    Data D(threshold,ss);
    Vec X(D.m),P(D.m),Q(D.m),Y(D.m),u(D.n),r(D.n),s(D.n),p(D.n),v(D.n);
    auto dot=[&](const Vec &x,const Vec &y){return cblas_ddot(D.n,x.data(),1,y.data(),1);};
    for(int t=1;t<=steps;t++){
        for(int i=0;i<D.m;i++)Q[i]=2*P[i]-X[i];
        D.trans(Q,r);D.precondition(r,s);
        p=s;double a=dot(r,s),a0=a;
        for(int k=0;k<sweeps&&a>1e-32;k++){
            D.gram(p,v);
            double z=a/dot(p,v);
            for(int j=1;j<D.n;j++){u[j]+=z*p[j];r[j]-=z*v[j];}
            D.precondition(r,s);
            double a1=dot(r,s),beta=a1/a;
            for(int j=1;j<D.n;j++)p[j]=s[j]+beta*p[j];a=a1;
        }
        D.mult(u,Y);
        for(int i=0;i<D.m;i++){X[i]=P[i];Y[i]=P[i]-Y[i];}
        for(auto &B:D.blocks){
            if(B.n==1){P[B.off]=max(Y[B.off],margin);continue;}
            for(int i=0;i<B.n;i++)Y[B.off+i*(i+1)/2+i]-=margin;
            B.project(Y,P);
            for(int i=0;i<B.n;i++)P[B.off+i*(i+1)/2+i]+=margin;
        }
        if(t==steps||t==1||t==10||t==50||t%100==0) {
            double d=0;for(int i=0;i<D.m;i++)d+=(X[i]-P[i])*(X[i]-P[i]);
            cerr<<setprecision(8)<<"step="<<t;D.stats(P);
            cerr<<" delta="<<sqrt(d)<<" pcg="<<sqrt(a/a0)<<" cpu="<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
    }
    cout<<setprecision(17);
    if(output==1)for(int i=0;i<D.m;i++)cout<<P[i]*D.A[i].factor<<'\n';
    if(output==2)for(int i=0;i<D.free;i+=2)cout<<i/2<<" "<<P[i]-P[i+1]<<'\n';
}
