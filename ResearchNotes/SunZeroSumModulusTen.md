# Sun’s zero-sum conjecture at modulus 10

**Result.** [Sun’s Conjecture 1.1(i)](https://arxiv.org/html/2606.18234v5) holds at modulus 10 without a parity restriction: among any 19 integers not divisible by 10, there are 10 or 11 whose sum is divisible by 10 but not by 100. This is a computer-assisted proof for one modulus, not the full conjecture or a priority claim. See [the broader research notes](SunZeroSumConjecture11i.md) and [the three-odd theorem](SunZeroSumThreeOdd.md).

## Reduction to finite exact consistency tests

Write each entry as $r+10q$, where $1\le r\le9$ and $q$ is taken modulo 10. Work one multiplicity vector $c_r$ at a time. If $c_r>10$, any two lifts of that residue can be swapped into a common pure ten-set; if all such sums vanished modulo 100 the lifts would agree. But then ten copies sum to $10r\not\equiv0\pmod{100}$. So only $c_r\le10$ needs enumeration. Multiplication by a unit of `Z/10Z` permutes profiles and preserves the existence of a good sum (take any lift of the unit coprime to 100).

A count vector $k$ is eligible if $0\le k_r\le c_r$, $\sum k_r\in\{10,11\}$, and $10\mid\sum rk_r$. Let $T_r$ be the sum of the quotients of class $r$; let $Q_r$ be their common value whenever any eligible vector has (0<k_r<c_r). Common values are forced in a counterexample by swapping any two members of a partially used class. Impose $T_r=c_rQ_r\pmod{10}$ for each such class. Every eligible vector then imposes
```text
sum_{r: k_r=c_r>0} T_r + sum_{r: 0<k_r<c_r} k_r Q_r = -(sum_r r k_r)/10 (mod 10).
```
Conversely, a solution supplies a counterexample lifting: for a split class give every member lift quotient $Q_r$; for a nonsplit class assign any quotients totaling $T_r$. Thus there is no loss even when $c_r$ is not invertible modulo 10. Check consistency modulo 2 and 5 separately; the Chinese remainder theorem combines the two systems.

## Replay

Compile [the C checker](check_sun_zero_sum_11i_n10.c) with `cc -O3 -Wall -Wextra check_sun_zero_sum_11i_n10.c -o sun10` and run `./sun10 10`. It visits all 2,220,075 profiles, dismisses 115,830 by the pure-ten argument, and checks 526,227 unit orbits. Every checked system is inconsistent. Turning off symmetry and testing 11-term equations first likewise eliminated all 2,104,245 remaining profiles; running the same algorithm at modulus 6 reproduced the known no-survivor outcome.
