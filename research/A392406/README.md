# Exact extremal values and all maximizing seeds for OEIS A392406

[sunmy0619](https://github.com/sunmy0619), with OpenAI Codex (gpt-6.3-astra), 13 December 2026. Computer-assisted proof, with short Python certificates.

This note addresses the quantitative question about [A392406](https://oeis.org/A392406). Earlier work on termination, the lower-bound constructions and finite calculations is credited below.

## Statement

Let $\rho$ record the lengths of the maximal constant runs of a nonempty finite integer word. Let $R$ be the number of applications of $\rho$ needed to reach a singleton. A singleton has $R=0$. On longer words $R(s)=1+R(\rho(s))$. A word with an equal adjacent pair shrinks at once, and a word without one becomes a word of ones, so this is well defined.

Starting with a seed $s$ of length $n$, repeatedly append $R$ of the current word. Count extensions up to and including the first term of the permanent constant tail, with a count of zero if that term is already in the seed. Under this convention the maximum is

$$
a(n)=T(n)=
\begin{cases}
6,5,5,7,9 & n=1,2,3,4,5\text{ respectively},\\
2n+1 & 6\le n\le19,\\
3n-18 & n\ge20.
\end{cases}
$$

Here is the complete list of equality cases. Any run labels satisfying the last-column condition and differing across consecutive runs work. In particular, there is a tie at 19.

| Seed length | Run lengths of the seed | Last seed entry |
|---|---|---|
| 1 | (1) | nonzero |
| 2 | (1,1) | different from 2 |
| 3 | (1,1,1) | different from 2 |
| 3 | (2,1) | 3 |
| 4 | (2,1,1) | 4 |
| 5 | (1,1,2,1) | 5 |
| 6 through 19 | (1,1,1,n−4,1) | 5 |
| 19 and above | (2,1,1,1,n−6,1) | 6 |

For the last row let $h=n-6$. The continuation adds $h-1$ copies of 6, then $h$ copies of 4, then $h$ copies of 5, then 4 forever. The count is $3h$.

## 1. Run boundaries

Write $(P,t)$ for concatenation and $b^t$ for a run of $t$ copies in a word. The resistance depends only on which adjacent entries are equal.

Suppose a word of length at least two is about to change symbol and its completed run record is $D$. The new symbol is $1+R(D)$. After writing it $t$ times the next symbol is $1+R(D,t)$. Thus the next run length is the least positive $t$ for which $R(D,t)\ne R(D)$, or infinite if none exists. Append a finite chosen length to $D$ and repeat. With $p$ the last entry of $D$, there are only two cases for $t$, equal or unequal to $p$. Test 1 first, then $p$ if $p>1$ and 2 otherwise.

For a fixed nonempty prefix $P$ and symbol $b$, the quantity $R(P,b^t)$ for positive $t$ is constant with at most one exception. Its first encoding is $(Q,c+t)$ with fixed $Q$ and $c$ equal to the number of trailing copies of $b$ in $P$. The only possible exception is when $c+t$ equals the last entry of $Q$. An empty $Q$ gives constant resistance.

Consequently a last entry $p\ge3$ can be chosen at most twice more in succession. Each choice requires a change in resistance as the multiplicity of $p$ increases by one, and only entering and leaving the exception could cause that. A record consisting entirely of copies of $p$ changes resistance only at the transition from one to two copies. The next finite choice, if any, must then be 1. After a choice in $\{1,2\}$ all finite choices are binary.

Let $B$ bound the sum of any consecutive binary choices, uniformly in the preceding record. Section 2 proves the sharp bound $B=18$. The sum of all further finite lengths plus one for the permanent run therefore satisfies

$$
G(D)\le 2p+B+1.
$$

In particular all continuations terminate. This inequality is deliberately loose when $p=1$ or $2$.

## 2. An exact bound on the binary part

For a binary candidate $w$ let $w_{[i]}$ be its prefix of length $i$. Form rows $(i,w_{[i]})$ for $0\le i\le |w|$. Whenever $w_{i+1}=2$, also include $(i,(w_{[i]},1))$ since the test of 1 must have failed to change the value. A row $(i,s)$ stands for $R(P,s)$ with the same unknown nonempty positive record $P$. Equal indices must give equal values and adjacent indices must give distinct values.

For each suffix record the empty case separately, and otherwise record its first letter and $\rho(s)$. First letters may be renamed consistently, since only their equality classes matter. Identical descriptions force equal values for any common prefix. Take the transitive closure of equality by index or description and reject a branch if adjacent indices coalesce.

Suppose the unknown prefix ends with the maximal run $a^t$. Enumerate $a$ among the observed first-letter classes and one fresh class. For each suffix write $s=(a^k,v)$, where $k=0$ if necessary and $v$ is empty or starts differently. The row description determines $k$ and $V=\rho(v)$. Then

$$
\rho(P,s)=(Q,t+k,V),
$$

where $Q$ encodes the part of $P$ preceding its last run. If $Q$ is empty, evaluate the values exactly as $1+R(t+k,V)$, except that $t=1$ and empty $s$ give zero. Otherwise replace the unknown prefix by $Q$ and each suffix by $(t+k,V)$. All values lose the same 1. Allowing any nonempty $Q$ preserves necessity.

Let $M$ be the maximum of 1 and all first entries of nonempty $V$ across the rows. It suffices to try $1\le t\le M+1$. Above $M$, no $t+k$ can equal the next entry, and equalities between the new first entries depend only on $k$. Both the descriptions up to renaming and the single-run evaluations have stabilized.

[sharp_tail.py](sharp_tail.py) branches to depth four, retaining every undecided branch at that depth. There is no assumption that four levels decide realizability. Build from the empty word one letter at a time, retaining a word only if both its prefix and suffix of length one less survived. The suffix condition is necessary since the preceding record can absorb the first letter. Apply the row test to each candidate. Induction shows that no realizable word can be lost.

| Number of choices | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Surviving words | 2 | 4 | 8 | 13 | 17 | 20 | 18 | 15 | 12 | 8 | 3 | 0 |
| Maximum sum | 2 | 4 | 6 | 7 | 9 | 11 | 12 | 13 | 15 | 16 | 18 | — |

Both bounds are sharp. Starting with the record of single digits 12112112212211212212211211212211211122, the rule selects $(2,1,2,1,1,2,2,2,1,2,2)$ and stops. A seed of length 56 with these original record entries as successive run lengths and labels $-1,-2,\dots$ changes immediately. Its extension count is 19 including the permanent run's first term.

## 3. From arbitrary seed length to a finite certificate

Assume $n\ge2$. A seed whose last symbol persists forever has score zero. In every other case write $D$ for the completed record just before the first new symbol, and $u$ for the number of copies added to the last seed run. Its exact score is $S=u+G(D)$.

A constant seed either changes immediately or stays constant. Otherwise let $h,t$ be its last two run lengths and let $P$ precede them. The next symbol $1+R(P,h,t)$ depends only on whether $t=h$. Hence the following cases are exhaustive. In each case $m$ denotes the sum of the entries of the prefix $P$ specified there.

**A. Immediate change.** Write the seed record as $(P,j)$, now taking $P$ to include everything before the last run. Then $D=(P,j)$, $u=0$, $n=m+j$. Since $S\le2j+B+1$, meeting or exceeding $T(n)\ge3n-18$ requires

$$
3m+j\le B+19.
$$

Take $j\ge1$, with $j\ge2$ when $m=0$.

**B. The last run grows until it matches the preceding length.** Here $1\le t<h$, the last symbol equals $1+R(P,h,1)$ and $R(P,h,1)\ne R(P,h,h)$. Then $D=(P,h,h)$, $u=h-t$, $n=m+h+t$. Reducing $t$ to 1 keeps the same $D$, increases the score by $t-1$ and decreases $n$ by $t-1$. Since $T$ is nondecreasing on $n\ge2$, it suffices to check $t=1$, and no $t>1$ can tie once the bound is established. Now $S\le3h+B$, hence

$$
3m\le B+15.
$$

The remaining unbounded parameter is $h$. Put $H=\max(3,1+\operatorname{last}(P),19-m)$ with last entry zero by convention on the empty prefix. Test $2\le h\le H$, including the endpoint. For $h\ge H$ the value of $h$ differs from the last entry of $P$ and from 1 and 2. Replacing only the occurrences of $h$ that come after $P$ by a new qualifying length preserves every adjacent equality, both in the initial comparison and in all subsequent tests. Induction gives a fixed number $r\le2$ of further choices of $h$, followed by a fixed binary word of sum $b$.

Thus $S=(1+r)h+b$, while $T=3(m+h+1)-18$ throughout this range. The difference has slope $r-2\le0$. A tie can persist past $H$ only if there is a tie at $H$ and $r=2$.

**C. Equal last lengths in the seed, followed by one extra copy.** Here $t=h$, the last symbol is $1+R(P,h,h)$ and $R(P,h,h)\ne R(P,h,h+1)$. We get $D=(P,h,h+1)$, $u=1$, $n=m+2h$. Since $S\le2h+B+4$, we need

$$
3m+4h\le B+22.
$$

If $t>h$ and the symbol does not change immediately, it never changes. This also holds when one of the required inequalities in B or C fails and there is no immediate change.

## 4. Finite comparison and reproducibility

With $B=18$ the cases require $m\le12$. Enumerate every ordered composition of each such $m$, including the empty composition of zero. Apply the bounds and the change tests in each case, then evaluate the exact score with the run rule. Every eligible record can be realized by choosing the last symbol as required and assigning the earlier labels backwards, avoiding equality across consecutive runs.

| Case | Checks | Above the bound | Equal representatives |
|---|---:|---:|---:|
| A | 16,380 | 0 | 2 |
| B | 12,110 | 0 | 18 |
| C | 4,266 | 0 | 1 |

The only equality at an unbounded B endpoint is $P=(2,1,1,1)$ and $h=14$. The further finite runs are precisely $(14,14)$, so equality persists for every larger $h$. The other representatives give the finite rows and the tie at 19 in the first table. At $n=1$ the seed 0 gives $0,1,3,4,4,\ldots$ as extensions and a nonzero seed gives $0,2,2,4,5,4,4,\ldots$. These count as 4 and 6. This completes the proof.

Run the following in this directory using Python 3.10 or later, standard library only.

```sh
python sharp_tail.py
python certificate.py
python raw_check.py
```

- [sharp_tail.py](sharp_tail.py) verifies the sharp binary bound and its witness, then calls the comparison in [certificate.py](certificate.py). It prints every equality representative and checks the expected set.
- [certificate.py](certificate.py) can also be run separately. It uses a different, weaker binary certificate. It recursively groups suffixes by their common first run, tests equality of encodings following a fresh letter, and uses the single-exception property on constant suffixes. When removing a first run of length $d$, the new common prefix ends in an entry at least $d$, so any smaller first letter is fresh. This gives $B=31$ and the same equality list after 491,825 comparisons.
- [raw_check.py](raw_check.py) independently appends one term at a time. It checks all 32,766 seed types through length 14 and examples through 73 and at 100, 257 and 512. This is a cross-check. The all-length argument is in Sections 1–4.

## Credits and limits

Frederik G. Faye gave the sequence definition, counting convention and long seed families in [OEIS A392406](https://oeis.org/A392406). Sean A. Irvine extended the table. See [jarik1999's termination proof](https://github.com/jarik1999/math-proofs/blob/8e67bd834ad16693368d8fdefe1db6389fc87d77/proofs/oeis-a392406/RunResistance.lean), [jh005479-sudo's forbidden-word proof](https://github.com/jh005479-sudo/open-math-agents/blob/961cd4b4f33e899d6314dc0b6ab347a7dcad340d/proofs/oeis-a392406.lean) for the principles used by the weaker certificate, and [ckpxgfnksd-max's run rule, finite census to 72 and partial optimality result](https://github.com/lefttosolve2/open-math-agents/pull/110823#issuecomment-7594501403). 

The contribution here is the all-length comparison, classification of equality and sharp binary bound. This work is submitted for scrutiny. It is a computer-assisted argument without an end-to-end Lean verification. No priority claim is made for termination or the previously known families.
