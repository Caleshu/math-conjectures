# Dorward's marked-partition order and the isotropic Grassmannian

In Dorward's M₁(m), an element is a strict partition λ with parts in [m], together with a mark b in 0,…,length(λ)−1. The order is componentwise on the parts and on b, and the rank is |λ|+b−1. The rank counts were identified previously with those of the Schubert cells of IG(m−1,2m). Here is a concrete comparison of the two orders and an exact finite extension of the Sperner check.

## A rank-preserving bijection and a strict inclusion of orders

Mark the part k=λ_(b+1), with parts listed in decreasing order. For each j in [m] except k, put m+j into a set I if j is a part of λ and put m+1−j into I otherwise. The pairs {m+j,m+1−j} are the complementary pairs of indices for the symplectic form. Hence I is a Schubert symbol of size m−1. The unique missing pair gives k and the upper-half indices reconstruct the remaining parts, so this is a bijection.

For the rank formula, start with all lower-half choices except the pair indexed k. For the increasing list p_i, the sum Σ(p_i−i) is k−1. Flipping label j to the upper half raises this sum by 2j−1. In the correction term counting pairs p_i+p_l>2m+1, a flipped label j contributes with every smaller label except k. For two flipped labels, allocate their pair to the larger label. The correction is therefore Σ over unmarked parts j of (j−1−1_{k<j}). Subtracting gives |λ|+b−1.

For each j put A_j(λ)=#{parts of λ at least j}. Comparing the counts of I at all upper-half thresholds is equivalent to comparing A_j(λ)−1_{k≥j}. Comparing lower-half thresholds is equivalent to comparing A_j(λ) itself. Thus the image of (λ,b) is below the image of (ν,b′) in Bruhat order exactly when A_j(λ)≤A_j(ν) and A_j(λ)−1_{k≥j}≤A_j(ν)−1_{k′≥j} for every j, where k′ is the marked part of ν.

A Dorward comparison has A_j(λ)≤A_j(ν) and b≤b′. The only danger for the second inequality is k<j≤k′ and equal A_j values. But then A_j(λ)≤b≤b′<b′+1≤A_j(ν), so the second inequality also holds. Thus the original poset is a spanning suborder of Bruhat, not merely equinumerous by rank.

## Exactly the extra Bruhat covers

Suppose a Bruhat cover does not belong to Dorward's order. The threshold criterion forces λ≤ν, so the mark index drops by r=b−b′≥1. The marked part must move upward from k to k′>k, since otherwise b′=A_(k′+1)(ν)≥A_(k+1)(λ)=b. The upper-half inequalities force A_j(ν)−A_j(λ)≥1 for k<j≤k′. On the other hand, at j=k′ they imply b′≥A_(k′)(λ), so r≤#{parts of λ strictly between k and k′}≤k′−k−1. The rank difference one gives |ν|−|λ|=r+1. Since this is also the sum of the threshold count differences, it is at least k′−k. All inequalities are equalities.

It follows that every intervening integer k+1,…,k′−1 is a part, k′ was absent, and ν is obtained by replacing k with k′ and marking k′. Conversely precisely these moves with k′≥k+2 meet the threshold inequalities and change rank by one. They keep all unmarked parts fixed. As an example in M₁(3), the Schubert cover from ((2,1),1) to ((3,2),0) is absent in Dorward's order. This pinpoints why the geometric proof of unimodality alone does not settle Sperner for the actual marked-partition order.

## Finite Sperner checks

The original paper reports checking through m=12. The attached program builds the actual Dorward covers. Their upward moves are an increase of the mark, introduction of part 1 when absent, or replacement of a part j<m by j+1 when absent. For each adjacent rank pair it finds a matching saturating the smaller side, then verifies the reciprocal match and the allowed cover in both directions. The matchings combine into disjoint chains. The program checks that their count equals the largest rank, so these are exact Sperner certificates for the tested m. Run `node check-dorward-m1-matching.cjs 18` from this folder. The checker uses no third-party dependencies.

Through m=18 the adjacent matchings succeed. For m=13,…,18 the widths are 1,394, 2,705, 5,263, 10,258, 20,012 and 39,075, respectively. At m=18 the program matches all 187 adjacent pairs among 2,359,296 elements and obtains 39,075 chains. There is no extrapolation beyond m=18. The all-m Sperner assertion remains open in this work.

- [Dorward, Proposition 3.5 and Conjectures 4.1–4.2](https://arxiv.org/pdf/2003.05073)
- [Buch, Chaput and Perrin, Section 8.1 for the symbol order and length](https://ow3.math.rutgers.edu/~asbuch/papers/qkpieri.pdf#page=28)
- [Published unimodality proof](Dorward112Unimodality.md)
- [Standalone exact adjacent matching checker](check-dorward-m1-matching.cjs)

For m≥2 the exact number of extra covers is (m−3)·2^(m−2)+1. For a distance t=k′−k≥2, there are m−t choices of k. Membership of every integer from k through k′ is prescribed and membership outside is arbitrary, giving (m−t)·2^(m−t−1) covers. Sum over 2≤t≤m−1.
