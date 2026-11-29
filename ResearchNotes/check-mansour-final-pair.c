#include <assert.h>
#include <stdio.h>
#include <stdint.h>

/* Literal generation of RGFs and scans of increasing position tuples.
 * A scan stops once there are three occurrences. */
static unsigned char word[13];
static int n;
static uint64_t total, first, second, first_two, second_two;

static int occurrences_capped(int which) {
    int k = 0;
    for (int a=0; a<n-4; ++a)
    for (int b=a+1; b<n-3; ++b) {
        if (word[a]>=word[b]) continue;
        for (int c=b+1; c<n-2; ++c) {
            if (which ? word[b]>=word[c] : word[a]!=word[c]) continue;
            for (int d=c+1; d<n-1; ++d) {
                if (word[d]!=word[b]) continue;
                for (int e=d+1; e<n; ++e)
                    if ((which ? word[e]==word[c] : word[e]>word[d]) && ++k==3)
                        return 3;
            }
        }
    }
    return k;
}

static void enumerate(int j, int largest) {
    if (j==n) {
        ++total;
        const int a=occurrences_capped(0), b=occurrences_capped(1);
        first+=(a==1); second+=(b==1);
        first_two+=(a==2); second_two+=(b==2);
        return;
    }
    for (int r=1; r<=largest+1; ++r) {
        word[j]=r;
        enumerate(j+1, r>largest ? r : largest);
    }
}

static uint64_t choose(int a, int b) {
    uint64_t result=1;
    for (int i=1; i<=b; ++i) result=result*(a-i+1)/i;
    return result;
}

static uint64_t expected(int length) {
    /* [u^j] C(u)^5 = 5/(2j+5) binomial(2j+5,j). */
    uint64_t result=0;
    for (int j=0; j<=length-5; ++j) {
        uint64_t c=5*choose(2*j+5,j)/(2*j+5);
        result+=c*choose(length-2,j+3);
    }
    return result;
}

int main(void) {
    const unsigned bell[14]={1,1,2,5,15,52,203,877,4140,21147,115975,678570,4213597,27644437};
    for (n=5; n<=13; ++n) {
        total=first=second=first_two=second_two=0;
        enumerate(0,0);
        assert(total==bell[n]);
        assert(second==expected(n));
        printf("n=%d %llu %llu\n",n,(unsigned long long)first,(unsigned long long)second);
        assert(first==second);
        if (n==8) assert(first_two==436 && second_two==435);
    }
    return 0;
}
