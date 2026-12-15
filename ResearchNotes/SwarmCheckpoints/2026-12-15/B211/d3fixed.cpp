// Necessary 5-row determinant tests for one nonlinear prime 3.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <ctime>
using namespace std;
using U=unsigned;using L=unsigned long long;
constexpr U q=64661,root=36481,p=53;
int mod(int x){x%=53;return x<0?x+53:x;}
U mul(U a,U b){return a*b%q;} // (q-1)^2 < 2^32
U add(U a,U b){a+=b;return a>=q?a-q:a;}
U sub(U a,U b){return a>=b?a-b:a+q-b;}
U power(U a,U n){U b=1;for(;n;n>>=1,a=mul(a,a))if(n&1)b=mul(b,a);return b;}
struct Ratio{
    U D,d,N,n;
    int match(int t,const U *W) const;
};
struct Eval{
    U w[p],step[p];
    U a[3],b[3],bn[3],c[3],cn[3],v[3],vn[3],minor;
    void init(U r){
        w[0]=1;for(int i=1;i<53;i++)w[i]=mul(w[i-1],r);
        U inv=power(sub(r,1),q-2);
        for(int i=0;i<53;i++)step[i]=mul(sub(w[i],1),inv);
    }
    void setup(const int* z){
        // First two rows eliminated from each remaining row.
        int S[2],H[2];
        for(int i=0;i<2;i++){S[i]=mod(z[i]+z[i+1]+z[i+2]+z[i+3]);H[i]=mod(-70*z[i]-23*z[i+1]-7*z[i+2]-2*z[i+3]);}
        for(int j=0;j<3;j++){
            int i=j+2;U t=step[z[i]];
            auto affine=[&](U x,U y){return add(x,mul(t,sub(y,x)));};
            int A=z[i]+z[i+1],B=A+z[i+2],C=B+z[i+3],V=-70*z[i]-23*z[i+1]-7*z[i+2]-2*z[i+3];
            a[j]=sub(w[mod(A)],affine(w[1],w[mod(1+z[2])]));
            b[j]=sub(j<2?w[mod(B)]:0,affine(w[mod(1+z[2])],w[mod(1+z[2]+z[3])]));
            bn[j]=w[mod(B)];
            c[j]=sub(j<1?w[mod(C)]:0,affine(w[S[0]],w[S[1]]));
            cn[j]=w[mod(C)];
            v[j]=sub(affine(w[H[0]],w[H[1]]),j<1?w[mod(V)]:0);
            vn[j]=sub(0,w[mod(V)]);
        }
        minor=sub(mul(a[0],b[1]),mul(a[1],b[0]));
    }
    Ratio eval(int h)const{
        U x=w[h],B=add(b[2],mul(bn[2],x));
        U k=sub(mul(a[1],B),mul(a[2],b[1]));
        U l=sub(mul(a[2],b[0]),mul(a[0],B));
        U D=add(add(mul(k,c[0]),mul(l,add(c[1],mul(cn[1],x)))),mul(minor,c[2]));
        U N=add(add(mul(k,v[0]),mul(l,add(v[1],mul(vn[1],w[mod(-2*h)])))),mul(minor,v[2]));
        return {D,mul(minor,mul(cn[2],x)),N,mul(minor,mul(vn[2],w[mod(-7*h)]))};
    }
} E[4];
U iv[q],pairid[q];
uint16_t logs[q*2];
int pairs[2*(q-1)+2];
void prep(){
    assert(power(root,p)==1&&root!=1);
    for(int i=2;i*i<=int(q);i++)assert(q%i);
    for(int i=0;i<4;i++)E[i].init(power(root,i+1));
    for(int i=1;i<int(q);i++)iv[i]=power(i,q-2);
    U g=2;while(power(g,(q-1)/2)==1||power(g,(q-1)/5)==1||power(g,(q-1)/53)==1||power(g,(q-1)/61)==1)g++;
    // q-1 = 64660 = 2^2 · 5 · 53 · 61.
    U r=1;for(int i=0;i<int(q)-1;i++){assert(i==0||r!=1);logs[r]=logs[r+q]=i;r=mul(r,g);}
    assert(r==1);
    for(int a=0;a<53;a++)for(int b=0;b<=a;b++){
        U h=add(E[0].w[a],E[0].w[b]);assert(h&&!pairid[h]);
        pairid[h]=1+a*53+b;pairs[logs[h]]=pairs[logs[h]+q-1]=1+a*53+b;
    }
}
int Ratio::match(int t,const U* W)const{
    U A=add(D,mul(d,W[t])),B=add(N,mul(n,W[mod(-2*t)]));
    if(!A)return !B?-1:0;
    return pairid[mul(B,iv[A])];
}
int lo,hi,secs,verbose;
int zz[8];FILE* keep;long long solved=0;
long long hit[53][53],tt,run,sing,pass,calls;
clock_t start;
void report(const char* flag){
    printf("%s %d %d now %d.%d secs %.3f rows %lld singular %lld pass %lld hits %lld\n",flag,lo,hi,zz[2],zz[3],double(clock()-start)/CLOCKS_PER_SEC,run,sing,pass,tt);
    for(int i=lo;i<hi;i++){
        printf("prefix %d",i);for(int j=0;j<53;j++)if(hit[i][j])printf(" %d:%lld",j,hit[i][j]);puts("");
    }fflush(stdout);
}
inline void survivor(int h,int t,int code,const Ratio& second){
    ++pass;
    for(int k=1;k<4;k++){
        Ratio r=k==1?second:E[k].eval(h);
        if(code==-1){
            int u=r.match(t,E[k].w);
            if(u>0){
                int a=(u-1)/53,b=(u-1)%53;
                while(a%(k+1))a+=53;
                while(b%(k+1))b+=53;
                u=1+53*(a/(k+1))+b/(k+1);
            }
            if(u==0)return;
            if(u!=-1)code=u;
        }else{
            U D=add(r.D,mul(r.d,E[k].w[t])),N=add(r.N,mul(r.n,E[k].w[mod(-2*t)]));
            U a=(code-1)/53,b=(code-1)%53;
            if(mul(D,add(E[k].w[a],E[k].w[b]))!=N)return;
        }
    }
    if(code>0)solved++;
    unsigned char v[8]={(unsigned char)zz[2],(unsigned char)zz[3],(unsigned char)zz[4],(unsigned char)zz[5],(unsigned char)h,(unsigned char)t,(unsigned char)(code<0?255:(code-1)/53),(unsigned char)(code<0?255:(code-1)%53)};
    assert(fwrite(v,1,8,keep)==8);
    ++tt;hit[zz[2]][zz[3]]++;
    if(verbose>0){
        printf("KEEP %d %d %d %d %d %d %d\n",zz[2],zz[3],zz[4],zz[5],h,t,code);
        --verbose;
    }
}
int main(int argc,char**argv){
    assert(argc==6);keep=fopen(argv[5],"wb");assert(keep);lo=atoi(argv[1]);hi=atoi(argv[2]);secs=atoi(argv[3]);verbose=atoi(argv[4]);
    assert(lo>=0&&lo<hi&&hi<=53);prep();start=clock();zz[1]=1;
    for(zz[2]=lo;zz[2]<hi;zz[2]++)for(zz[3]=0;zz[3]<53;zz[3]++)for(zz[4]=0;zz[4]<53;zz[4]++)for(zz[5]=0;zz[5]<53;zz[5]++){
        if((++calls&4095)==0&&clock()-start>secs*CLOCKS_PER_SEC){report("LIMIT");return 2;}
        for(auto& ev:E)ev.setup(zz);
        for(int h=0;h<53;h++){
            ++run;
            Ratio r=E[0].eval(h),s=E[1].eval(h);
            if(r.d==0){
                ++sing;
                int u=r.match(0,E[0].w);
                if(u)for(int t=0;t<53;t++)survivor(h,t,u,s);
                continue;
            }
            U X=mul(r.D,iv[r.d]),Y=mul(r.N,iv[r.n]);
            int c=logs[r.n]-logs[r.d];if(c<0)c+=q-1;
            int off=c+q-1;
            for(int t=0;t<53;t++){
                U e=E[0].w[t],f=E[0].w[(106-2*t)%53];
                if(X+e==q||Y+f==q){
                    if(X+e==q&&Y+f==q)survivor(h,t,-1,s);
                    continue;
                }
                int z=off+int(logs[Y+f])-int(logs[X+e]);
                if(z>=2*int(q-1))z-=q-1;
                int id=pairs[z];
                if(id)survivor(h,t,id,s);
            }
        }
    }
    assert(fclose(keep)==0);printf("resolved %lld\n",solved);report("DONE");
}
