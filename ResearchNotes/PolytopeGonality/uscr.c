/* Exact order of the uniform scrambles E_k (eggs = all connected k-vertex sets) for a graph with n <= 30.

   egg-cut(k) = min |E(A, A^c)| over A such that both G[A] and G[A^c] have a component with >= k vertices.
   hitting(k) = min |X| such that every component of G - X has < k vertices.
   Both are computed by enumerating all 2^n subsets. The order of E_k is min(egg-cut, hitting), and
   every scramble order is a lower bound on gonality (Harp-Jackson-Jensen-Speeter, Theorem 4.1).

   Build: gcc -O3 -march=native -o uscr uscr.c ; run: ./uscr graphs/NAME.txt */
#include <stdio.h>
#include <stdint.h>
static int n; static uint32_t nb[32];
static int maxcomp(uint32_t S) {
  int best = 0; uint32_t rem = S;
  while (rem) {
    uint32_t c = rem & -rem, fr = c;
    while (fr) {
      uint32_t nf = 0;
      for (uint32_t t = fr; t; t &= t - 1) nf |= nb[__builtin_ctz(t)];
      nf &= S & ~c; c |= nf; fr = nf;
    }
    int s = __builtin_popcount(c); if (s > best) best = s; rem &= ~c;
  }
  return best;
}
int main(int argc, char **argv) {
  FILE *f = fopen(argv[1], "r"); int m;
  if (!f || fscanf(f, "%d %d", &n, &m) != 2 || n > 30) return 1;
  for (int i = 0; i < m; i++) { int u, v; if (fscanf(f, "%d %d", &u, &v) != 2) return 1; nb[u] |= 1u << v; nb[v] |= 1u << u; }
  uint32_t full = (1u << n) - 1;
  int cut[33], hit[33];
  for (int k = 0; k <= 32; k++) { cut[k] = 1 << 30; hit[k] = 1 << 30; }
  for (uint32_t A = 1; A < full; A++) {
    uint32_t B = full & ~A;
    int a = maxcomp(A), b = maxcomp(B), e = 0;
    for (uint32_t t = A; t; t &= t - 1) e += __builtin_popcount(nb[__builtin_ctz(t)] & B);
    int mk = a < b ? a : b;
    for (int k = 1; k <= mk; k++) if (e < cut[k]) cut[k] = e;
    int x = __builtin_popcount(A);
    for (int k = b + 1; k <= n; k++) if (x < hit[k]) hit[k] = x;   /* X = A leaves components of size <= b */
  }
  int best = 0, bk = 0;
  for (int k = 2; k <= n / 2; k++) {
    int o = cut[k] < hit[k] ? cut[k] : hit[k];
    printf("k=%2d egg-cut=%3d hitting=%3d order=%3d\n", k, cut[k], hit[k], o);
    if (o > best) { best = o; bk = k; }
  }
  printf("best uniform scramble order = %d (k=%d)\n", best, bk);
  return 0;
}
