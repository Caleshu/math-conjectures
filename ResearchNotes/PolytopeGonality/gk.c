/* Divisor search for small graphs (n <= 128, max degree <= 16).

   gk GRAPH exh D [P ID]     Exhaustive: is there an effective divisor of degree D with a chip on vertex 0
                             and positive rank? Any positive-rank divisor is equivalent to an effective one
                             with a chip on vertex 0, and adding chips keeps positive rank, so "none" proves
                             gonality > D. With P and ID, runs chunk ID of P (chunks cover every divisor;
                             divisors with fewer than SPLIT occupied vertices are checked in every chunk).
   gk GRAPH rank2 D [P ID]   Same, for rank >= 2 (second gonality).
   gk GRAPH anneal D SEED ITERS
                             Heuristic search for a positive-rank divisor of degree D (upper bounds only).

   Graph file: "n m" then m lines "u v" (0-based).
   Build: gcc -O3 -march=native -o gk gk.c -lm */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#define MAXN 128
#define MAXD 16
static int n, deg[MAXN], adj[MAXN][MAXD];
static unsigned long long rs = 88172645463325252ULL;
static unsigned long long xr(void) { rs ^= rs << 13; rs ^= rs >> 7; rs ^= rs << 17; return rs; }
static double ur(void) { return (xr() >> 11) * (1.0 / 9007199254740992.0); }

/* q-reduce D in place by Dhar's burning algorithm. D must be nonnegative away from q. Returns D[q]. */
static int reduce(int *D, int q) {
  int burnt[MAXN], cnt[MAXN], st[MAXN];
  for (;;) {
    memset(burnt, 0, sizeof(int) * n); memset(cnt, 0, sizeof(int) * n);
    int sp = 0, nb = 1; burnt[q] = 1; st[sp++] = q;
    while (sp) {
      int u = st[--sp];
      for (int k = 0; k < deg[u]; k++) {
        int w = adj[u][k];
        if (burnt[w]) continue;
        if (++cnt[w] > D[w]) { burnt[w] = 1; st[sp++] = w; nb++; }
      }
    }
    if (nb == n) return D[q];
    int t = 1 << 30;
    for (int u = 0; u < n; u++) if (!burnt[u] && cnt[u] > 0 && D[u] / cnt[u] < t) t = D[u] / cnt[u];
    if (t == 1 << 30 || t < 1) t = 1;
    for (int u = 0; u < n; u++) if (!burnt[u]) {
      D[u] -= t * cnt[u];
      for (int k = 0; k < deg[u]; k++) { int w = adj[u][k]; if (burnt[w]) D[w] += t; }
    }
  }
}
/* number of vertices v (up to stop) such that D - v is not equivalent to an effective divisor */
static int fails(const int *D, int stop) {
  int f = 0, T[MAXN];
  for (int v = 0; v < n; v++) {
    if (D[v] > 0) continue;
    memcpy(T, D, sizeof(int) * n);
    if (reduce(T, v) == 0 && ++f >= stop) return f;
  }
  return f;
}
/* rank >= 2: D - v - w equivalent to effective for every pair v <= w */
static int rank_ge2(const int *D) {
  int T[MAXN];
  for (int v = 0; v < n; v++) for (int w = v; w < n; w++) {
    memcpy(T, D, sizeof(int) * n);
    if (T[w] > 0) T[w]--; else { if (reduce(T, w) < 1) return 0; T[w]--; }
    if (T[v] > 0) continue;
    if (reduce(T, v) < 1) return 0;
  }
  return 1;
}
static int D0[MAXN], found = 0, mode2 = 0, P = 1, ID = 0;
static const int SPLIT = 3;
static long long checked = 0, sc = 0;
static void rec(int pos, int left, int depth) {
  if (found) return;
  if (pos == n - 1) {
    D0[pos] = left; checked++;
    int ok = mode2 ? rank_ge2(D0) : (fails(D0, 1) == 0);
    if (ok) {
      found = 1; printf("WINNER:");
      for (int i = 0; i < n; i++) if (D0[i]) printf(" %d:%d", i, D0[i]);
      printf("\n");
    }
    return;
  }
  int lo = (pos == 0) ? 1 : 0;
  for (int c = lo; c <= left; c++) {
    D0[pos] = c;
    int nd = depth + (c > 0);
    if (c > 0 && nd == SPLIT && P > 1) { if ((sc++) % P != ID) continue; }
    rec(pos + 1, left - c, nd);
    if (found) return;
  }
  D0[pos] = 0;
}
int main(int argc, char **argv) {
  if (argc < 4) { fprintf(stderr, "usage: see source\n"); return 2; }
  FILE *f = fopen(argv[1], "r"); int m;
  if (!f || fscanf(f, "%d %d", &n, &m) != 2) return 1;
  for (int i = 0; i < m; i++) {
    int u, v; if (fscanf(f, "%d %d", &u, &v) != 2) return 1;
    adj[u][deg[u]++] = v; adj[v][deg[v]++] = u;
  }
  const char *mode = argv[2]; int d = atoi(argv[3]);
  if (!strcmp(mode, "exh") || !strcmp(mode, "rank2")) {
    mode2 = !strcmp(mode, "rank2");
    if (argc > 5) { P = atoi(argv[4]); ID = atoi(argv[5]); }
    rec(0, d, 0);
    printf("%s d=%d chunk=%d/%d checked=%lld found=%d\n", mode, d, ID, P, checked, found);
    return 0;
  }
  rs ^= (unsigned long long)atoll(argv[4]) * 0x9E3779B97F4A7C15ULL; for (int i = 0; i < 10; i++) xr();
  long long iters = atoll(argv[5]); int D[MAXN] = {0};
  for (int i = 0; i < d; i++) D[xr() % n]++;
  int fl = fails(D, n), best = fl, B[MAXN]; memcpy(B, D, sizeof B);
  for (long long it = 0; it < iters && best > 0; it++) {
    double T = 2.0 * (1.0 - (double)it / iters) + 1e-3; int E[MAXN]; memcpy(E, D, sizeof(int) * n);
    int a; do a = xr() % n; while (E[a] == 0);
    int b = (ur() < 0.5) ? adj[a][xr() % deg[a]] : (int)(xr() % n);
    E[a]--; E[b]++;
    int g = fails(E, n);
    if (g <= fl || ur() < exp((fl - g) / T)) { memcpy(D, E, sizeof(int) * n); fl = g; if (fl < best) { best = fl; memcpy(B, D, sizeof B); } }
  }
  printf("anneal d=%d best_fails=%d", d, best);
  if (best == 0) { printf(" :"); for (int i = 0; i < n; i++) if (B[i]) printf(" %d:%d", i, B[i]); }
  printf("\n");
  return 0;
}
