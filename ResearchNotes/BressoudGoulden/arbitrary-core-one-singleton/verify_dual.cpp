// Independent certificate for arbitrary doubled cores. Only C++17 and signed
// __int128 are needed. Build: c++ -std=c++17 -O3 verify_dual.cpp -o verify_dual
// Usage: ./verify_dual [first last] [--rows]   (defaults to 10 49)
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using I = std::int64_t;
using Wide = __int128;
using Vec = std::vector<I>;
using Three = std::array<Vec,3>;
constexpr I S = I(1)<<46;

void insist(bool good, const char* why) {
    if (!good) throw std::runtime_error(why);
}

I down(Wide a, int b) {
    // Floor, including for negative inputs. The proof bounds all quotients.
    return I(a >= 0 ? a/b : -((-a+b-1)/b));
}

I at(const Vec& p, int i) {
    return 0 <= i && i < int(p.size()) ? p[i] : 0;
}

Vec convolve(const Vec& p, int width, int denominator) {
    // A lower array times [width]_q / denominator, rounded down.
    Vec out(p.size()+width-1);
    I sum=0;
    for (int i=0; i<int(out.size()); ++i) {
        sum += at(p,i) - at(p,i-width);
        out[i]=down(sum,denominator);
        insist(-3*S <= out[i] && out[i] <= 3*S, "interval bound");
    }
    return out;
}

struct Layer {
    Vec d, e;
    Layer(int n, int k) : d{S,-S}, e{-S,2*S,-S} {
        // d bounds Delta D_k, e bounds -Delta^2 D_k, at the common
        // scale S/(2^n n!). Every layer starts from scratch.
        for (int j=1; j<=n; ++j) {
            int width = 2*j-(j<=n-k);
            d=convolve(d,width,2*j);
            e=convolve(e,width,2*j);
        }
        insist(int(d.size())==n*n-(n-k)+2 && e.size()==d.size()+1,"kernel length");
    }
};

Three bare(const std::vector<Layer>& layers, int n, int b) {
    Three a;
    for (auto& row : a) row.resize(n*n+2*n+3);
    for (int k=0; k<=n; ++k) {
        const auto& d=layers[k].d;
        const auto& e=layers[k].e;
        int first=k+3*std::max(b-k,0), last=k+3*std::min(b,n-k);
        insist(first<=last && last+e.size()<=a[0].size(),"shift bounds");
        // Symmetry of D_k makes the reflection of its first difference
        // equal to its negative. Use the reflection of a lower bound.
        for (int i=first; i<last+int(e.size()); ++i) {
            I l=3*S, h=3*S, v=3*S;
            for (int t=first; t<=last; t+=3) {
                int s=i-t;
                l=std::min(l,at(d,s));
                h=std::min(h,at(d,int(d.size())-1-s));
                v=std::min(v,at(e,s));
            }
            a[0][i]+=l;
            a[1][i]+=h;
            a[2][i]+=v;
        }
    }
    return a;
}

struct Stage {
    int j, count=0, gap[25], x[25];
    explicit Stage(int j_) : j(j_) {
        insist(1<=j && j<=48,"stage");
        for (int g=j%2; g<=j; g+=2) {
            gap[count]=g;
            x[count++]=3*g*g-j*(j+2);
        }
        insist(x[0]<=0,"moment origin");
    }
    Vec operator()(const Vec& f) const {
        Vec a(f.size()+4*j);
        std::copy(f.begin(),f.end(),a.begin()+2*j);
        Vec q(f.size()+2*j);
        I y[25];
        int hull[25];
        for (int t=0; t<int(q.size()); ++t) {
            const I* p=a.data()+t+j;
            int imin=0;
            for (int v=0; v<count; ++v) {
                y[v]=p[-gap[v]]+p[gap[v]];
                if (y[v]<y[imin]) imin=v;
            }
            if (x[imin]<=0) {
                // The constant minorant has slope zero.
                q[t]=down(y[imin],2);
            } else {
                // The hull only suggests a nonpositive slope. The loop below
                // certifies the lower intercept against EVERY allowed gap.
                int m=0;
                for (int v=0; v<count; ++v) {
                    while (m>=2) {
                        int r=hull[m-2], s=hull[m-1];
                        if (Wide(y[s]-y[r])*(x[v]-x[s]) <
                            Wide(y[v]-y[s])*(x[s]-x[r])) break;
                        --m;
                    }
                    hull[m++]=v;
                }
                int i=0;
                while (i+1<m && x[hull[i+1]]<=0) ++i;
                insist(i+1<m,"hull crossing");
                int r=hull[i], s=hull[i+1];
                int den=x[s]-x[r];
                I num=y[s]-y[r];
                insist(den>0 && num<=0,"dual slope");
                Wide intercept=Wide(den)*y[0]-Wide(num)*x[0];
                for (int v=1; v<count; ++v)
                    intercept=std::min(intercept,Wide(den)*y[v]-Wide(num)*x[v]);
                // The candidate intercept is <= den*y[v]-num*x[v] for all v.
                // The expectation of x is <=0 and num<=0.
                // The constant minorant is also valid and bounds the result
                // below by min(y)/2 before rounding, regardless of the hull.
                intercept=std::max(intercept,Wide(den)*y[imin]);
                q[t]=down(intercept,2*den);
            }
            insist(-200*S<=q[t] && q[t]<=200*S,"stage bound");
        }
        return q;
    }
};

int main(int argc,char** argv) {
    int first=10,last=49;
    bool rows=false;
    if (argc==3 || argc==4) {
        first=std::stoi(argv[1]);
        last=std::stoi(argv[2]);
        if (argc==4) {
            insist(std::string(argv[3])=="--rows","third argument");
            rows=true;
        }
    } else insist(argc==1,"usage: verify_dual [first last] [--rows]");
    insist(1<=first && first<=last && last<=49,"bounds");
    std::cout<<"n b_values max_width curvature_checks ties\n";
    if (rows) std::cout<<"# row n b A Z ties\n";
    int count=0, tests=0, zeros=0;
    for (int n=first; n<=last; ++n) {
        std::vector<Layer> layers;
        for (int k=0; k<=n; ++k) layers.emplace_back(n,k);
        int high=0, nr=0, nz=0;
        for (int b=0; b<=n; ++b) {
            Three a=bare(layers,n,b);
            for (int j=1; j<n; ++j) {
                Stage step(j);
                for (Vec& p : a) p=step(p);
            }
            int N=2*n*n+n+3;
            for (auto& row : a) insist(int(row.size())==N,"final range");
            int A=0, Z=N-1, ties=0;
            while (A<N && a[0][A]>=0) ++A;
            while (Z>=0 && a[1][Z]>=0) --Z;
            for (int i=A+1; i<=Z; ++i) {
                if (a[2][i]<0) {
                    std::cerr<<"FAIL n="<<n<<" b="<<b<<" A="<<A<<" Z="<<Z
                             <<" i="<<i<<" lower="<<a[2][i]<<"\n";
                    return 1;
                }
                ++nr;
                ties+=(a[2][i]==0);
            }
            if (rows) std::cout<<"row "<<n<<" "<<b<<" "<<A<<" "<<Z<<" "<<ties<<"\n";
            high=std::max(high,Z-A);
            ++count;
            nz+=ties;
        }
        std::cout<<n<<" "<<n+1<<" "<<high<<" "<<nr<<" "<<nz<<std::endl;
        tests+=nr;
        zeros+=nz;
    }
    std::cout<<"PASS: b_values="<<count<<" curvature_checks="<<tests<<" ties="<<zeros<<"\n";
}
