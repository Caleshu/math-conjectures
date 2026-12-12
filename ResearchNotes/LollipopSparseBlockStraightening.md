# Straightening one sparse 2-connected block on a lollipop handle

Let \(HT(G)\) be the sum over unordered pairs of the larger of the two directional hitting times for simple random walk.

**Theorem.** Let \(C\) be a \(k\)-vertex core, \(k\ge80\), with at most \(k/4\) missing neighbors per vertex. Run a prefix path of length \(a\) from the core to \(x\), attach a simple 2-vertex-connected block \(D\) of order \(s\ge3\) and at most \(2s\) edges at \(x\), and run a suffix path of length \(b\) from any vertex \(y\) of \(D\). Apart from these identifications, all pieces are disjoint. A zero-length prefix identifies \(x\) with a core vertex, a zero-length suffix is allowed, and \(y=x\) is allowed. Assume \(\ell=a+s-1+b\le k\). Replace \(D\) by a path on its vertices starting at \(x\), and attach the suffix at the far end. This strictly increases \(HT\). If \(\ell\ge k/2\), the original graph is strictly below \(L(k+\ell,k)\) by the [dense-core completion theorem](LollipopDenseCorePendantForest.md).

The theorem concerns one sparse block; it does not settle exact global maximality in [Palacios, Tamura, Wiberg and Petojević, §3](https://arxiv.org/abs/2611.34295). It includes one terminal or internal cycle, one chorded cycle, and a single 2-connected block with multiple cycles if it meets the edge bound. For a simple cycle, the operation can retain its old edges except one incident to the entrance; for a general block it may add new edges to form the path. The 12-call MathResearchLab follow-up supplied the cycle and one-chord comparisons; the proof below uses a uniform resistance bound to extend them. The independent terminal-cycle comparison agreed on the overlapping case. No Lean or priority claim is made. The [AFTD fixed-girth theorem](https://rainwangphy.github.io/aftd-platform/blog/2026-12-06-op-3056/) compares unicyclic graphs at fixed girth, not this operation.

## Proof

Use \(q=|E(C)|\), \(e=q+a\), \(d=|E(D)|\), \(m=e+d+b\), and \(h=d-(s-1)\). Then \(1\le h\le s+1\) and straightening deletes \(h\) net edges. The core and prefix comprise \(U\), of size \(u=k+a\), including \(x\). The hypotheses give \(q\ge3k^2/8-k/2\ge k^2/3\), \(d+b\le2k+2\), and \(m\le5e/4\). Write \(H,H'\) for the old and new directed times and \(M(v,w)=\max\{H(v,w),H(w,v)\}\).

**Basic estimates.** Times add at mandatory intermediate vertices. A bridge crossing from an endpoint on a shore with \(p\) internal edges has expected time \(2p+1\); summing the degree-multiplied first-step equations on that shore proves this. Distinct core vertices have at least \(k/2-2\) common neighbors, yielding by parallel paths a resistance bound \(5/k\). Attachments do not change this resistance. Since \(m\le\binom{k}{2}+2k+2\), the commute identity gives a directed core time at most \(6k\) before or after straightening. Similarly, two internally vertex-disjoint paths between vertices of \(D\) have total length at most \(s\); their parallel resistance is at most \(s/4\). Attached pieces carry no current between block vertices, so \(M(i,j)\le2mR^D_{ij}\le ms/2\) there.

**Pairs in \(U\).** At each prefix bridge, outward crossing exceeds inward crossing by more than \(6k\), since the upstream shore contains \(q\) core edges and the downstream shore contains at most \(2k+2\) edges. Thus a pair involving a positive depth of the prefix has its larger time pointing outward; that time is unchanged because it hits its target before entering the modified block. In addition \(H'(v,x)=H(v,x)\) and \(H(x,v)\le H(v,x)+6k\) for every \(v\in U\). For a core target \(j\), eliminate the attached graph from the first-step equations. It adds forcing \(2(m-q)\) at the core attachment vertex \(r\) if \(r\ne j\), and zero if \(r=j\). This follows by summing the degree-multiplied equations over all vertices outside the core and then using the equation at \(r\). The resulting core voltage increment per unit of forcing is nonnegative and at most \(R^C_{rj}\le5/k\) by the voltage maximum principle. Reducing the forcing by \(2h\) therefore costs at most \(5h(k-1)\) over all core-pair maxima.

**Pairs in or adjoining \(D\).** Order the new path as \(0,\ldots,s-1\) from \(x\). Its forward time from \(i\) to \(j>i\) is at least \(2e(j-i)\). Define
\[
B=(s-1)s(e-m/2)\ \ge\ (s-1)3es/8\ \ge\ (s-1)e.
\]
For each \(v\in U\setminus\{x\}\), an old maximum to block vertex \(i>0\) is at most \(H(v,x)+6k+ms/2\); the new forward time is at least \(H(v,x)+2ei\). Hence those pairs gain at least \(B-6k(s-1)\). For pairs entirely in \(D\), the average new forward time is at least \(2e(s+1)/3\) by the average separation of path positions. This exceeds the upper bound \(ms/2\le5es/8\) on the old average.

**Pairs meeting the suffix.** Let \(w_j\) be its vertex of depth \(j\), \(1\le j\le b\), and let \(T_j=H(y,w_j)\). The outward direction wins across every suffix bridge in both graphs, since its starting shore contains the core and the inward starting shore has at most \(b\) edges. The new outward time from the new suffix root is \(T_j-2hj\), by the loss of \(h\) upstream edges at each crossing. An old maximum between \(i\in D\) and \(w_j\) is at most \(T_j+2mR^D_{iy}\), including \(i=y\). The new forward time is at least \(T_j-2hj+2e(s-1-i)\). Summing over \(i\) yields gain at least \(B-2hsj>0\): indeed \(h/(s-1)\le2\) and \(3e/8>4k\).

For \(v\in U\setminus\{x\}\) the old maximum to \(w_j\) is at most \(H(v,x)+6k+2mR^D_{xy}+T_j\). Its pair score therefore gains at least
\[
2e(s-1)-ms/2-6k-2hj
\ \ge\ ((11/8)s-2)e-6k-2(s+1)k\ \ge\ e.
\]
For the last inequality, after subtracting \(e\), the right side is increasing in \(s\), and at \(s=3\) it is \(9e/8-14k>0\). When \(b>0\), pairs entirely in its positive-depth vertices lose \(2h\binom{b+1}{3}=hb(b^2-1)/3\) by summing the changes in the outward times. The \((u-1)b\) pairs between \(U\setminus\{x\}\) and the suffix cover this loss: \(h\le s+1\le k+1\), \(b\le k-2\), and \((k+1)(k-2)^2 < (k-1)k^2\le3(u-1)e\). If \(b=0\) these sums vanish.

These pair classes are disjoint; \(x\) is included in both \(U\) and \(D\), but is never paired with itself or counted twice. Keeping only the gain between \(U\setminus\{x\}\) and \(D\setminus\{x\}\) and subtracting the loss on core pairs gives
\[
HT(G')-HT(G)\ \ge\ (u-1)(s-1)(e-6k)-5h(k-1)>0,
\]
since \(h\le2(s-1)\), \(u\ge k\), \(e\ge k^2/3\), and \(k\ge80\). This is an exact deterministic comparison.
