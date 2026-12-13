// A071093, odd parts. Standard C++17, no external libraries or input files.
// workdir=$(mktemp -d)
// c++ -O3 -std=c++17 ResearchNotes/check-propp-a071093-continuity.cpp -o "$workdir/check"
// "$workdir/check"
//
// The draft proves that indices 0..17 suffice for the sign modulo 4
// on each branch, and differences of orders 1..38 suffice on each of
// the eight progressions for the additional least-period certificate.
// All arithmetic below is exact modulo the indicated power of two.

#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using U = std::uint16_t;
using Mat = std::vector<std::vector<U>>;
constexpr unsigned mod = 1024;            // required odd part
constexpr unsigned square_mod = 2 * mod;  // after all divisions
constexpr unsigned raw_mod = 2 * square_mod;
constexpr int degree_at_four = 17;
constexpr int check_order = 38;
constexpr int max_m = 4 * check_order + 3;
constexpr int max_n = 4 * max_m + 3;
constexpr int width = max_n + 2;
static_assert(std::numeric_limits<unsigned>::digits >= 32, "requires 32-bit unsigned");
static_assert(raw_mod <= 65536 && mod == 1024, "precision and storage");

void require(bool ok, const std::string& what) {
    if (!ok) throw std::runtime_error(what);
}
unsigned inv(unsigned a, unsigned mask) {
    require((a & 1) != 0, "inverse of even residue");
    unsigned x = 1;
    for (int j = 0; j < 4; ++j) x = (x * (2u - a*x)) & mask;
    require((a*x & mask) == 1, "inverse failed");
    return x;
}
int log_floor(int i) {
    int k = 0;
    while (i > 1) { i /= 2; ++k; }
    return k;
}
int valuation(unsigned x) {
    if (!x) return 10; // lower bound for a residue zero modulo 1024
    int v = 0;
    while ((x & 1) == 0) { ++v; x /= 2; }
    return v;
}

// Direct signed Pfaffian with pivot order independent of the boundary
// determinant. Its only division by an even number removes a factor 2
// from every entry of the remaining alternating form simultaneously.
unsigned direct(int n) {
    const int N = n*(n+1)/2;
    Mat a(N, std::vector<U>(N));
    std::vector<bool> alive(N, true);
    unsigned mask = 2*mod - 1;
    auto put = [&](int i, int j, unsigned val) {
        a[i][j] = val & mask;
        a[j][i] = (0u - val) & mask;
    };
    for (int r=1; r<=n; ++r) {
        for (int j=0; j<r; ++j) {
            int i=r*(r-1)/2 + j;
            if (j+1<r) put(i,i+1,(r&1) ? 1u : 0u-1u);
            if (r<n) {
                put(i,i+r,1);
                put(i,i+r+1,(r&1) ? 0u-1u : 1u);
            }
        }
    }
    unsigned pf = 1;
    int removed = 0;
    for (int count=N; count;) {
        int p=-1, q=-1;
        for (int i=0; i<N && p<0; ++i) if (alive[i]) {
            for (int j=i+1; j<N; ++j) if (alive[j] && (a[i][j]&1)) {
                p=i; q=j; break;
            }
        }
        if (p<0) {
            require(mask == 2*mod-1, "second halving");
            mask = mod-1;
            removed += count/2;
            for (int i=0; i<N; ++i) if (alive[i])
                for (int j=0; j<N; ++j) if (alive[j]) a[i][j] /= 2;
            continue;
        }
        for (int i=p+1; i<q; ++i) if (alive[i]) pf = 0u-pf;
        pf = (pf * a[p][q]) & mask;
        unsigned recip = inv(a[p][q],mask);
        alive[p] = alive[q] = false;
        count -= 2;
        std::vector<int> left, right;
        for (int i=0; i<N; ++i) if (alive[i]) {
            if (a[p][i]) left.push_back(i);
            if (a[q][i]) right.push_back(i);
        }
        for (int i : left) {
            const unsigned c = (0u - recip*a[p][i]) & mask;
            for (int j : right) if (i!=j) put(i,j,a[i][j]+c*a[q][j]);
        }
    }
    require(removed == (n+1)/4, "valuation in direct Pfaffian");
    return pf & (mod-1);
}

unsigned determinant(Mat& a) {
    constexpr unsigned mask=square_mod-1;
    const int n=static_cast<int>(a.size());
    unsigned det=1;
    for (int k=0; k<n; ++k) {
        int p=k;
        while (p<n && !(a[p][k]&1)) ++p;
        require(p<n, "singular normalized boundary determinant");
        if (p!=k) { a[k].swap(a[p]); det=0u-det; }
        const U* pivot=a[k].data();
        det=(det*pivot[k]) & mask;
        unsigned recip=inv(pivot[k], mask);
        for (int i=k+1; i<n; ++i) {
            U *row=a[i].data();
            unsigned mult=(recip*row[k]) & mask;
            if (mult) for (int j=k+1; j<n; ++j)
                row[j]=(row[j]-mult*pivot[j]) & mask;
        }
    }
    return det;
}

// B is the last-row defect with the right-hand free entries equal
// to the standard coordinate vectors. This unit triangular change
// of the seed basis has determinant one.
unsigned normalized_square(int n, const Mat& B) {
    int h = n/2;
    Mat a(n, std::vector<U>(n));
    for (int i=0; i<n; ++i) {
        for (int j=0; j<h; ++j) a[i][j]=B[i+1][j] & (square_mod-1);
        for (int j=h; j<n; ++j) {
            int t=n-1-j;
            unsigned v=B[i+1][j] + (j==t ? 0u : B[i+1][t]);
            require((v&1)==0, "boundary parity");
            a[i][j]=(v/2) & (square_mod-1);
        }
    }
    unsigned u=determinant(a);
    return ((h&1) ? 0u-u : u) & (square_mod-1);
}
unsigned choose_root(unsigned sq, unsigned sign) {
    unsigned root=0;
    for (unsigned t=sign; t<mod; t+=4) if ((t*t & (square_mod-1))==sq) {
        require(root==0, "ambiguous unit square root");
        root=t;
    }
    require(root!=0, "no unit square root");
    return root;
}

using Values = std::array<std::array<unsigned, max_m+1>,2>;
Values counts() {
    Values table{};
    table[0][0]=1;
    require(direct(0)==1, "empty triangle");
    int comparisons=1;
    Mat prev(width,std::vector<U>(width)), cur=prev, next=prev, B=prev;
    cur[1][0]=1;
    for (int n=1; n<=max_n; ++n) {
        const unsigned h=(n&1)?1u:0u-1u;
        // Rows have positions 1..n, with zero padding at both ends.
        for (int i=1; i<=n; ++i) {
            for (int j=0; j<n; ++j)
                B[i][j]=(h*(unsigned(cur[i+1][j])-cur[i-1][j])
                        -prev[i][j]-h*prev[i-1][j]) & (raw_mod-1);
        }
        if (n%4==0 || n%4==3) {
            const int e=n%2, m=n/4;
            const unsigned sign = e ? 1u : ((1u+unsigned(m*(m+1))) & 3u);
            unsigned sq=normalized_square(n,B);
            unsigned u=choose_root(sq,sign);
            if (m<=degree_at_four) {
                unsigned oracle=direct(n);
                require((oracle & 3u)==sign,"modulo-four sign at side "+std::to_string(n));
                require(oracle==u,"boundary mismatch at side "+std::to_string(n));
                ++comparisons;
            }
            table[e][m]=u;
        }
        if (n==max_n) break;
        // The storage recycled as next previously had at most n-2
        // rows of entries, so its new rightmost row is entirely zero.
        next[n+1][n]=1;
        for (int i=n; i>=1; --i) {
            for (int j=0; j<=n; ++j)
                next[i][j]=(h*next[i+1][j]-(j<n?B[i][j]:0u)) & (raw_mod-1);
        }
        prev.swap(cur); cur.swap(next);
    }
    require(comparisons==2*(degree_at_four+1), "comparison count");
    std::cout<<"Compared "<<comparisons<<" direct signed Pfaffians. Computed "
             <<2*(max_m+1)<<" odd parts through side "<<max_n<<".\n";
    return table;
}

void check_published(const Values& table) {
    // OEIS A071093, indices 0..12, as decimal strings.
    const char* p[]={
        "1","2","6","2196","37004","2317631400","216893681800",
        "2326335506123418128","1208982377794384163088",
        "2220650888749669503773432361504",
        "6408743336016148761893699822360672",
        "2015895925780490675949731718780144934779733312",
        "32307672245407537492814937397129549558917000333504"
    };
    for (int k=0; k<=12; ++k) {
        int v=(k+1)/2;
        unsigned y=0;
        for (char c : std::string(p[k])) y=(10*y+unsigned(c-'0')) % (mod<<v);
        require(y==(table[k&1][k/2]<<v), "published term "+std::to_string(k));
    }
    std::cout<<"Matched the 13 displayed OEIS counts modulo the working precision.\n";
}

int main() {
    try {
        auto table=counts();
        check_published(table);
        const unsigned block[] = {1,1,3,5,3,5,1,1};
        for (int k=0; k<2*(max_m+1); ++k)
            require((table[k&1][k/2]&15u)==block[k%8], "initial block modulo 16");
        const int initial[2][4][3] = {
            {{4,5,8},{6,5,8},{10,5,8},{4,5,8}},
            {{4,5,9},{4,5,10},{8,5,10},{6,5,9}}
        };
        int tested=0;
        for (int e=0; e<2; ++e) for (int r=0; r<4; ++r) {
            std::array<unsigned,check_order+1> row{};
            for (int i=0; i<=check_order; ++i) row[i]=table[e][4*i+r];
            std::cout<<"e="<<e<<" r="<<r<<"  valuations for orders 1, 2, 3: ";
            for (int i=1; i<=check_order; ++i) {
                for (int j=0; j<=check_order-i; ++j) row[j]=(row[j+1]-row[j]) & (mod-1);
                int v=valuation(row[0]);
                if (i<=3) {
                    require(v==initial[e][r][i-1], "table of valuations");
                    std::cout<<(v==10 ? "10+" : std::to_string(v))<<' ';
                }
                if (i==1) {
                    require(v>=4, "first difference");
                    if (e==0 && r==0) require(v==4, "smallest half shift");
                    if (e==0 && r==1) require(v>=5, "higher half shifts");
                } else if (i==2) {
                    require(v==5, "second difference");
                } else {
                    require(v>=5+log_floor(i), "high difference");
                    if (i>=4) require(v==10, "orders 4 through 38 modulo 1024");
                }
                ++tested;
            }
            std::cout<<'\n';
        }
        require(tested==304, "difference count");
        std::cout<<"All "<<tested<<" difference checks passed. Orders 4 through 38"
                 <<" vanish modulo 1024.\n";
        std::cout<<"Odd parts modulo 16: 1 1 3 5 3 5 1 1.\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr<<"Failed: "<<e.what()<<'\n';
        return 1;
    }
}
