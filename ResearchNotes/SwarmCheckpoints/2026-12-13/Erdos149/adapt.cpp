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
#include <random>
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

struct Data{
    int n,m,free,nd,base;
    double slack;
    vector<int> sid;
    Vec scale,speed;
    vector<int> active;
    Vec gram,buf;
    vector<Block> blocks;
    vector<int> pos,order,start,index;
    Vec c,A,factor;
    Data(double param,double sl):slack(sl){
        int b;
        cin>>n>>b>>free;
        if(!cin||n<2||n>40000)throw runtime_error("input");
        c.resize(n);pos.resize(n);for(auto &v:c)cin>>v;
        for(auto &i:pos)cin>>i;
        FILE* maskfile=fopen("mask7.txt","r"); if(!maskfile)throw runtime_error("mask");
        for(auto &i:pos){
            int h; if(fscanf(maskfile,"%d",&h)!=1)throw runtime_error("mask index");
            if(h==0&&!i)i=2;
        }
        fclose(maskfile);
        vector<vector<pair<int,double>>> rows(n);
        m=0;
        for(int z=0;z<b;z++){
            int h;cin>>h;
            blocks.emplace_back(h,m);
            for(int i=0;i<h;i++)for(int j=0;j<=i;j++){
                int cnt;cin>>cnt;
                for(int s=0;s<cnt;s++){
                    int p;double w;cin>>p>>w;
                    if(!cin||p<0||p>=n)throw runtime_error("row");
                    if(p)rows[p].emplace_back(m,w*(i==j?1.:M_SQRT2));
                }
                m++;
            }
        }
        vector<double>norm(m,0);
        for(int j=1;j<n;j++)for(auto [i,x]:rows[j])norm[i]+=abs(x);
        factor.resize(m);
        speed.assign(n,0.);sid.assign(n,-1);scale.assign(n,1.);vector<int> removed(m);for(int j=1;j<n;j++)if(!pos[j]) {
            auto &row=rows[j];
            for(auto[i,x]:row)if(i>=free&&x==1&&norm[i]==1.){
                auto it=lower_bound(blocks.begin(),blocks.end(),i,[](const Block&u,int v){return u.off<v;});
                if(it!=blocks.end()&&it->off==i&&it->n==1){removed[i]=1;sid[j]=i;break;}
            }
        }
        for(int i=0;i<m;i++)factor[i]=pow(max(norm[i],1.),-param);
        for(auto&B:blocks)if(B.n>1) {
            vector<double>s(B.n);
            for(int i=0;i<B.n;i++)s[i]=sqrt(factor[B.off+i*(i+1)/2+i]);
            for(int i=0;i<B.n;i++)for(int j=0;j<=i;j++)factor[B.off+i*(i+1)/2+j]=s[i]*s[j];
        }
        for(int j=0;j<n;j++){
            start.push_back(A.size());
            double d=0;
            for(auto [i,x]:rows[j]){
                if(removed[i])continue;double y=x*factor[i]; d+=y*y;
                index.push_back(i);A.push_back(y);
            }
            if(j){
                if(d<=0){if(c[j]||pos[j])throw runtime_error("empty row");continue;}
                scale[j]=sqrt(d);c[j]/=sqrt(d);for(int k=start.back();k<(int)A.size();k++)A[k]/=sqrt(d);
                order.push_back(j);
            }
        }
        start.push_back(A.size());
        for(int j:order)if(pos[j])active.push_back(j);
        order.erase(remove_if(order.begin(),order.end(),[&](int j){return pos[j]!=0;}),order.end());
        base=active.size();reset();
    }
    double residual(const Vec &v,int j)const{
        double w=c[j];
        for(int k=start[j];k<start[j+1];k++)w+=A[k]*v[index[k]];
        return w;
    }
    void enlarge(int limit,Vec &X,Vec &P,double margin){
        vector<pair<double,int>> q;
        int positive=0,prev=0,carry=0;
        for(int j:order){
            if(sid[j]<0)throw runtime_error("slack");
            double z=residual(P,j)+margin;
            if(z>0)positive++;
            q.emplace_back(z>0?-z:-z/(1e-5+speed[j]),j);
        }
        sort(q.begin(),q.end());
        prev=active.size()-base;vector<char>was(n,0);for(int j:active)was[j]=1;
        active.resize(base);
        for(int i=0;i<min(limit,int(q.size()));i++){
            auto [z,j]=q[i];active.push_back(j);
            if(was[j])carry++;
            P[sid[j]]=X[sid[j]]=max(margin,-residual(P,j)/slack);
        }
        cerr<<" positive="<<positive<<" near="<<q.size()<<" prev="<<prev<<" carry="<<carry;
        reset();
    }
    void reset(){
        nd=active.size();
        buf.resize(nd);
        if(int(gram.capacity())<nd*nd)Vec().swap(gram);
        gram.assign(nd*nd,0.);
        vector<vector<pair<int,double>>> inc(m);
        for(int i=0;i<nd;i++){
            int j=active[i];
            for(int k=start[j];k<start[j+1];k++)inc[index[k]].emplace_back(i,A[k]);
        }
        for(auto &row:inc)for(auto [i,x]:row)for(auto [j,y]:row)gram[i+nd*j]+=x*y;
        for(int i=base;i<nd;i++)gram[i+nd*i]+=slack*slack;
        int info;
        dpotrf_("L",&nd,gram.data(),&nd,&info);
        if(info)throw runtime_error("dependent rows");
        cerr<<" nd="<<nd<<" ";
        cerr<<"cpu="<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    void project(Vec &v){
        for(int i=0;i<nd;i++){
            int j=active[i];
            double w=c[j];
            for(int k=start[j];k<start[j+1];k++)w+=A[k]*v[index[k]];
            if(i>=base)w+=slack*v[sid[j]];
            buf[i]=w;
        }
        int one=1,info;
        dpotrs_("L",&nd,&one,gram.data(),&nd,buf.data(),&nd,&info);
        if(info)throw runtime_error("solve error");
        for(int i=0;i<nd;i++){
            int j=active[i];
            for(int k=start[j];k<start[j+1];k++)v[index[k]]-=A[k]*buf[i];
            if(i>=base)v[sid[j]]-=slack*buf[i];
        }
    }

    double align(const Vec &org,const Vec &now,double pad){
        vector<pair<double,double>> div;
        double old=0,cur=0;
        for(int j:order){
            double a=residual(org,j)+pad,b=residual(now,j)+pad;
            speed[j]=max(.85*speed[j],abs(a-b));
            if(a<=0&&b<=0)continue;
            div.emplace_back(a,b-a);
            if(a>0)old+=a*a;
            if(b>0)cur+=b*b;
        }
        double lo=0,hi=1;
        for(int x=0;x<32;x++){
            double z=(lo+hi)/2,w=0;
            for(auto [a,b]:div)w+=b*max(0.,a+b*z);
            if(w>0)hi=z;else lo=z;
        }
        double loss=0;
        for(auto [a,b]:div){double k=max(0.,a+b*hi);loss+=k*k;}
        cerr<<" mix="<<hi<<" old="<<old<<" new="<<cur<<" loss="<<loss;
        return min(1.,max(.01,hi));
    }
    void sweep(Vec &R,int dir,double gamma=1.)const{
        const int N=order.size();
        auto Z=R.data();auto v=A.data();auto p=index.data();
        for(int ii=0;ii<N;ii++){
            int j=order[dir?N-ii-1:ii];
            int lo=start[j],hi=start[j+1];
            double t=c[j];
            for(int h=lo;h<hi;h++)t+=v[h]*Z[p[h]];
            if(t>0)for(int h=lo;h<hi;h++)Z[p[h]]-=v[h]*t*gamma;
        }
    }
    void stats(const Vec&P)const{
        double a=0,b=0,c1=0;
        for(int j=1;j<n;j++){
            double w=c[j];
            for(int k=start[j];k<start[j+1];k++)w+=A[k]*P[index[k]];
            if(!pos[j]&&w<=0)continue;
            a+=abs(w);b=max(b,abs(w));
            if(pos[j])c1+=abs(w);
        }
        cerr<<" abs="<<a<<" max="<<b<<" face="<<c1;
    }
};
int main(int argc,char**argv){
    ios_base::sync_with_stdio(false);cin.tie(nullptr);
    int steps=argc>1?atoi(argv[1]):500;
    double param=argc>2?atof(argv[2]):.5;
    int sweeps=argc>3?atoi(argv[3]):1;
    double margin=argc>4?atof(argv[4]):1e-7;
    int output=argc>5?atoi(argv[5]):0;
    double relax=argc>6?atof(argv[6]):1.55;
    int warm=argc>7?atoi(argv[7]):450;
    double rate=argc>8?atof(argv[8]):.5;
    int limit=argc>9?atoi(argv[9]):1600;
    int startfile=argc>11?atoi(argv[11]):0;
    double pad=argc>12?atof(argv[12]):0.;
    Data D(param,rate);
    double damping=argc>10?atof(argv[10]):.6;
    Vec backup(D.m),X(D.m),U(D.m),P(D.m),R(D.m),Q(D.m),Y(D.m);
    if(startfile>0){
        string file="session"+to_string(startfile)+".bin";
        auto in=fopen(file.c_str(),"rb");
        if(!in||int(fread(P.data(),sizeof(double),D.m,in))!=D.m)throw runtime_error("snapshot");
        fclose(in);X=P;
    }
    for(int t=1;t<=steps;t++){
        if(t>warm && ((t-warm-1)%sweeps)==0){X=P;D.enlarge(limit,X,P,margin);backup=P;}
        for(int i=0;i<D.m;i++)R[i]=Q[i]=2*P[i]-X[i];
        if(t>warm&&pad)for(int i=D.base;i<D.nd;i++)D.c[D.active[i]]+=pad;
        D.project(R);
        if(t>warm&&pad)for(int i=D.base;i<D.nd;i++)D.c[D.active[i]]-=pad;
        double r=0;
        for(int i=0;i<D.m;i++){
            X[i]+=relax*(R[i]-P[i]);
            Y[i]=X[i];
        }
        for(auto &B:D.blocks){
            if(B.n==1){P[B.off]=max(Y[B.off],margin);continue;}
            for(int i=0;i<B.n;i++)Y[B.off+i*(i+1)/2+i]-=margin;
            B.project(Y,P);
            for(int i=0;i<B.n;i++)P[B.off+i*(i+1)/2+i]+=margin;
        }
        if(t==steps||t==warm||(t>warm&&(t-warm)%sweeps==0)) {
            if(t>warm) {
               double q=D.align(backup,P,pad/10);
               if(damping>0)q=damping;else q=max(.01,min(1.,-damping*q));
               for(int i=0;i<D.m;i++)P[i]=backup[i]+q*(P[i]-backup[i]);
            }
            for(int i=0;i<D.m;i++)r+=(R[i]-P[i])*(R[i]-P[i]);
            cerr<<setprecision(8)<<"step="<<t;D.stats(P);
            if(output>=10){
              string file="session"+to_string(output)+".bin";
              auto out=fopen(file.c_str(),"wb");
              if(!out||int(fwrite(P.data(),sizeof(double),D.m,out))!=D.m)throw runtime_error("snapshot write");
              fclose(out);
            }
            cerr<<" t0="<<P[0]*D.factor[0]-P[1]*D.factor[1]<<" delta="<<sqrt(r)<<" cpu="<<double(clock())/CLOCKS_PER_SEC<<endl;
        }
    }
    if(output>=10)return 0;
    for(int j:D.order)P[D.sid[j]]=max(0.,-D.scale[j]*D.residual(P,j));
    cout<<setprecision(17);
    if(output==1)for(int i=0;i<D.m;i++)cout<<P[i]*D.factor[i]<<'\n';
    if(output==2)for(int i=0;i<D.free;i+=2)cout<<i/2<<" "<<P[i]*D.factor[i]-P[i+1]*D.factor[i+1]<<'\n';
}
