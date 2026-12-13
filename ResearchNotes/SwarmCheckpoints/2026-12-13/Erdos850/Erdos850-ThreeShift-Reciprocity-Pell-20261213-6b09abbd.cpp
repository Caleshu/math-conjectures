// Companion to the three-shift draft. Check the last odd-prime multiplier
// obstruction. Requires C++17, GMP and GMPXX. Build and run with assertions.
// No block starts or partners are enumerated.
#ifdef NDEBUG
#error "Assertions are part of the certificate."
#endif
#include <gmpxx.h>
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>

using std::min;
using Word = std::uint64_t;
using Big = mpz_class;

static int ceil_div(int n, int d) {
    assert(n>0 && d>0);
    return (n+d-1)/d;
}
static int bitlen(Word x) {
    int k=0;
    while(x) { ++k; x>>=1; }
    return k;
}
static Word wpow(Word x, int n) {
    Word a=1;
    while(n) {
        if(n&1) a*=x;
        n>>=1;
        x*=x;
    }
    return a;
}
static Word mask(int n) {
    assert(0<n && n<=64);
    return n==64 ? ~Word(0) : (Word(1)<<n)-1;
}
static Word root64(int t, int g, int sign, int b, int n) {
    assert(0<n && n<=64);
    if(b>=n) return mask(n);
    Word r=mask(b);
    for(int j=b; j<n; j*=2) {
        Word v=wpow(r,g-1), u=wpow(r,t)<<b;
        Word f=1+r*v*(u+sign)*(2*u+sign);
        Word q=v*(g+3*sign*(g+t)*u+2*(g+2*t)*u*u);
        Word a=1;
        for(int k=1; k<min(j,n-j); k*=2) a*=2-q*a;
        r-=a*f;
    }
    r&=mask(n);
    Word u=wpow(r,t)<<b;
    assert(((1+wpow(r,g)*(u+sign)*(2*u+sign)) & mask(n))==0);
    return r;
}
static Big powmod(const Big& x, int n, const Big& modulus) {
    Big r;
    mpz_powm_ui(r.get_mpz_t(),x.get_mpz_t(),n,modulus.get_mpz_t());
    return r;
}
static void low(Big& z, int n) {
    mpz_fdiv_r_2exp(z.get_mpz_t(),z.get_mpz_t(),n);
}
static Big root(int t, int g, int sign, int b, int n) {
    if(n<=64) return Big(static_cast<unsigned long>(root64(t,g,sign,b,n)));
    if(b>=n) return (Big(1)<<n)-1;
    int j=n;
    while(j>64 && (j+1)/2>b) j=(j+1)/2;
    Big r;
    if(j>64) {
        j=b;
        r=(Big(1)<<b)-1;
    } else {
        r=static_cast<unsigned long>(root64(t,g,sign,b,j));
    }
    while(j<n) {
        int k=min(2*j,n);
        Big modulus=Big(1)<<k;
        Big v=powmod(r,g-1,modulus);
        Big u=powmod(r,t,modulus)<<b;
        low(u,k);
        Big u2=2*u*u;
        low(u2,k);
        Big f=1+v*r*(1+3*sign*u+u2);
        low(f,k);
        assert(mpz_divisible_2exp_p(f.get_mpz_t(),j));
        Big q=v*(g+3*sign*(g+t)*u+(g+2*t)*u2);
        low(q,k-j);
        Big a, m=Big(1)<<(k-j);
        int ok=mpz_invert(a.get_mpz_t(),q.get_mpz_t(),m.get_mpz_t());
        assert(ok);
        r-=a*f;
        low(r,k);
        j=k;
    }
    Big mod=Big(1)<<n;
    Big u=powmod(r,t,mod)<<b;
    Big f=1+powmod(r,g,mod)*(u+sign)*(2*u+sign);
    assert(mpz_divisible_2exp_p(f.get_mpz_t(),n));
    return r;
}
static void exact(const Big& r, int t, int g, int sign, int b) {
    if(r<3) return;
    Big p=r+1;
    if(mpz_scan1(p.get_mpz_t(),0)!=static_cast<unsigned long>(b)) return;
    // A cheap further necessary condition when the candidate has many bits.
    int d=static_cast<int>(mpz_sizeinbase(r.get_mpz_t(),2))-1;
    if(d>128) {
        int n=min((2*t+g)*d+2*b,2*d+64);
        Big mod=Big(1)<<n;
        Big u=powmod(r,t,mod)<<b;
        Big f=1+powmod(r,g,mod)*(u+sign)*(2*u+sign);
        if(!mpz_divisible_2exp_p(f.get_mpz_t(),n)) return;
    }
    Big u, v;
    mpz_pow_ui(u.get_mpz_t(),r.get_mpz_t(),t);
    u<<=b;
    mpz_pow_ui(v.get_mpz_t(),r.get_mpz_t(),g);
    Big f=1+v*(u+sign)*(2*u+sign);
    if(mpz_popcount(f.get_mpz_t())==1) {
        std::cerr<<"Unexpected hit "<<r<<" "<<t<<" "<<g<<" "<<sign<<" "<<b<<"\n";
        std::abort();
    }
}
int main(int argc, char** argv) {
    static_assert(sizeof(unsigned long)>=8);
    int start=1, end=2999;
    if(argc==3) { start=std::atoi(argv[1]); end=std::atoi(argv[2]); }
    assert((argc==1||argc==3) && 1<=start && start<=end && end<=2999);
    Word small=0, roots=0, long_roots=0, remaining=0;
    int max_b=0, max_n=0;
    for(int t=start; t<=end; ++t) {
        for(int g=1; g<=2*t+3; g+=2) {
            int s=(g-1)/2, h=(t+s-1)/g, rho=t+s-h*g;
            if(h==0) {
                if(t<=4) for(int p=3; p<720; p+=2) {
                    int b=1;
                    while((p+1)%(1<<(b+1))==0) ++b;
                    for(int sign : {-1,1}) { ++small; exact(Big(p),t,g,sign,b); }
                }
                continue;
            }
            int E=2*rho-1+2*(rho<g), F=2*min(g-rho,s+1)-1;
            int B=bitlen(Word(16)*(t+1)*g*g);
            for(int b=1; ; ++b) {
                int U=2*t+3+b;
                if(g>=3) {
                    U=min(U,ceil_div(8*h+8+2*b,E));
                    if(F>0) U=min(U,ceil_div(4*h+4+2*b,F));
                }
                if(U<b) break;
                int J=ceil_div(U,b);
                if(b>2+(J+1)*B) break;
                if(g>=3 && (3*E>=2*(8*h+8+2*b) || 3*F>=2*(4*h+4+2*b))) continue;
                if(U<=1) continue;
                int n=U+(t>=34 ? 32 : 0);
                assert(n*2<=3*(2*t+g)+4*b);
                max_b=std::max(max_b,b);
                max_n=std::max(max_n,n);
                for(int sign : {-1,1}) {
                    ++roots;
                    if(n>64) ++long_roots;
                    Big r=root(t,g,sign,b,n);
                    if(mpz_sizeinbase(r.get_mpz_t(),2)>static_cast<unsigned long>(U)) continue;
                    ++remaining;
                    exact(r,t,g,sign,b);
                }
            }
        }
    }
    std::cout<<"t="<<start<<".."<<end<<", h=0 checks "<<small
             <<", roots "<<roots<<" ("<<long_roots<<" over 64 bits)"
             <<", max b "<<max_b<<", max bits "<<max_n
             <<", final tests "<<remaining<<", no hits.\n";
}
