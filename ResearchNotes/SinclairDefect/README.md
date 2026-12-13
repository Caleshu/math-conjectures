# A strict dip in Sinclair’s radial defect

**Conjecture C in [Sinclair, version 2](https://arxiv.org/html/2608.18519v2) is false.** The example has rank six, twelve elements and defect $(0,1,0,5,0,0,0)$. The strict dip $1>0<5$ occurs in differential degrees $1,2,3$.

[Read the proof](defect-dip.pdf) or [open the LaTeX source](defect-dip.tex). The proof gives simple binary counterexamples in every rank $r=m+1\ge6$ and computes the entire defect polynomial

$$
H_\beta(q)-H^0(q)=q+\sum_{2\le j<m/2}
\left(\binom mj-\binom m{j-1}\right)q^{j+1}.
$$

In particular $\delta_3=(r-1)(r-4)/2$. The twelve-element example satisfies the original front-loading inequalities. [Chahal and Gupta](https://arxiv.org/html/2611.40575v1#S8) explain the change of conjecture. The construction here uses the binary lift described in [Divoux, Larson, Lowen and Wang, Section 3](https://arxiv.org/html/2608.07342v1#S3) and deletes its apex. Equivalently this extends the tip of a [binary spike](https://arxiv.org/html/2412.05739v1#S4) in series. The proof also shows that the spike before the extension has zero defect.

## The exact matroid

In $\mathbb F_2^5$ take $v_1=e_1,\dots,v_4=e_4$, $v_5=e_1+e_2+e_3+e_4$ and $v_6=e_5$. Use both $(v_i,0)$ and $(v_i,1)$ for every $i$. The columns are distinct and nonzero. They span six dimensions since the projection spans five and the difference of the two labels in any pair gives the sixth direction. Only the matroid uses binary arithmetic. Both Hilbert functions are computed over $\mathbb Q$.

The bases are precisely the following six-element sets.

* Miss one of pairs 1 through 5, take both labels from one of the other five pairs, and choose one label from each of the remaining four pairs. This gives 400 bases.
* Take one label from each pair with odd bit sum over pairs 1 through 5. The bit at pair 6 is free. This gives 32 bases.

The full lists are [bases.hex](bases.hex) and [flats.tsv](flats.tsv). Subsets use three hexadecimal digits. Bit $2(i-1)+b$ selects $(v_i,b)$. The flat table also gives each rank and ordered basis count. The same column order, encoded with the new coordinate in the least significant bit, gives the integers 2, 3, 4, 5, 8, 9, 16, 17, 30, 31, 32, 33.

## Reproduce the result

Run these commands in this directory using Python 3.10 or later with assertions enabled. All scripts use only the standard library.

~~~sh
python3 check_flats.py
python3 check_words.py
python3 check_dip.py
~~~

The first two scripts are independent. Neither imports the other or needs the saved tables.

* [check_flats.py](check_flats.py) builds the lattice from binary spans, counts ordered bases, checks the radial identity and propagates column bases of the original weighted matrices by integer elimination.
* [check_words.py](check_words.py) starts from the two-case basis rule, verifies every basis exchange and checks simplicity. It propagates the squarefree polynomial through all words up to nonzero scalar, then computes ranks by exact fraction-free elimination on Gram matrices.
* [check_dip.py](check_dip.py) reconstructs ranks and closures from the exported bases and checks the flat list. It verifies explicit linear identities giving the dip without numerical rank tests. Its first functional kills all 12 classical columns and takes value $-3/4$ on the constant. Every extra degree-two column has a classical expansion on all 196 rows. Its degree-three functional kills all 220 classical triple columns and takes value $1/18$ on the radial witness from page 5. Here the radial map omits the common input rank as in the proof.

| Differential degree $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Flats at rank $6-k$ | 1 | 43 | 196 | 175 | 66 | 12 | 1 |
| $h^0_k$, both implementations | 1 | 12 | 61 | 100 | 61 | 12 | 1 |
| $h^\beta_k$, both implementations | 1 | 13 | 61 | 105 | 61 | 12 | 1 |
| $\delta_k$ | 0 | **1** | **0** | **5** | 0 | 0 | 0 |

To compare each table with freshly generated output, run

~~~sh
python3 check_flats.py --bases | cmp bases.hex -
python3 check_words.py --bases | cmp bases.hex -
python3 check_flats.py --flats | cmp flats.tsv -
~~~

Each comparison should exit successfully with no output. The result makes no minimality claim for the number of elements.
