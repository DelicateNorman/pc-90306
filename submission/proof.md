# Fluctuations and packet limits for erasure feedback

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Physics Commons PC-90306 / Partial solution / 18 December 2026

## 1. Two converses

In $n$ uses of the qubit erasure channel, Alice sends $k\ge1$
qubits entangled with an untouched reference $R$ of dimension
$2^k$. Let $\epsilon$ be one minus the final overlap with
the maximally entangled target. Alice and Bob start without
shared entanglement. Only classical communication from Bob to
Alice is free [1]. At erasure probability $1/2$, the known
feedback transmission rate lies between $1/4$ and $1/3$
[2]. Generating entanglement instead of transmitting the
given qubits is a different task.

**Theorem 1 (all protocols).** Allow arbitrary adaptive
encoders, quantum memories and receiver instruments with
classical feedback. If $k=n/3+r\sqrt n+o(\sqrt n)$, then
for a standard normal variable $G$,
$$
        \liminf_{n\to\infty}\sqrt n\,\epsilon
          \ \ge\ \mathbb E[(9r/4-G)_+] .                      \tag{1}
$$
In particular at $k=\lfloor n/3\rfloor$ the right side is
$1/\sqrt{2\pi}$. Section 4 gives the extension to other erasure
probabilities, and §5 a reliability bound below the ceiling.
This concerns a known *upper bound*, not a claim that the
channel has capacity $1/3$ or the right side is achievable.

**Theorem 2 (packet protocols).** In the coherent teleportation
model of §6 the exact rate is $1/4$. This permits adaptive
mixing of nonlinear plain and superdense packets, generation
of new entanglement and recycling. At a fixed rate above
$1/4$ the overlap decays exponentially. Below $1/4$ an explicit
fixed-length protocol has exponentially small infidelity.

The two results have different scopes. We do **not** show
that arbitrary feedback protocols admit a packet representation.
The exact unrestricted rate is left open.

\newpage

## 2. Keeping the erasure record

Let the erasure probability be $0<p<1$, write $s=1-p$,
and denote the iid delivery indicators by $D_i$, of mean
$s$. Use base-two entropy throughout. Let $e(d)$ be the
infidelity conditional on the entire flag string $d$, averaged
over everything else. Set
$$
     b(d)=h_2(e(d))+e(d)\log_2(4^k-1)\le1+2k e(d).
$$

**Record lemma.** There exist weights $0\le g_i\le2$ depending
only on the first $i-1$ flags such that for every flag string
$$
      \sum_{i:d_i=1}g_i\ge2k-b(d),\qquad
      \sum_{i:d_i=0}g_i\le n-k+b(d).                          \tag{2}
$$
This refines the information accounting in Leung, Lim and Shor
[2, Theorem 2]. The error term here is linear in $k e(d)$ up
to binary entropy. We give the argument including the accounting
for receiver measurements.

Condition on the flags, which may be read without disturbing
the transmitted qubits, and grant their feedback. Purify
Alice's local operations and keep her private work registers.
Simulate private classical randomness and measurements coherently,
retaining a record. Refine Bob's instruments to a single Kraus
operator per outcome and keep or refine any discarded systems;
extra classical outcomes may be ignored in the protocol. The
parties may use the actual prescribed feedforward. Conditional
on the history, the global state of $R$, Alice, Bob and the
erased qubits is pure. Successful transmissions transfer a
system to Bob and other transmissions transfer it to the
erasure environment $E$.


All entropy expressions at a stage are averages of branch
entropies, not entropies of mixtures. Conditioning also on
future flags does not affect a past history's law. The argument
uses arbitrary finite memories and feedback alphabets with no
bound on their sizes. For general classical records use
conditional averages instead of sums; one can take Kraus
densities on the occupied supports relative to the outcome
law, by taking the matrix density of the instrument's positive
Choi measure and decomposing it into rank-one terms. On each
refined path every bipartition has finite Schmidt rank: local
isometries and single Kraus maps do not increase it, and a
qubit transfer increases it by at most a factor two. Thus
local support compression suffices even with larger work spaces.
The same bounds pass to limits of protocols at fixed $n,k$
by compactness of the finite array of weights and continuity
of $b$.

\newpage

## 3. Proof of the record lemma

Write $B$ for Bob's memory. Immediately before each use Alice
holds $A'C$ with $C$ about to be sent. Define
$$
 \begin{aligned}
 x_i&=S(C|B), &\alpha_i&=S(C|BR),\\
 z_i&=-S(C|A')=S(C|BRE),\qquad
 &g_i&=S(C)-\alpha_i=I(C:BR).
 \end{aligned}
$$
The duality in $z_i$ uses purity. As explained in §2 these
are averaged given the previous flags. Set
$U=\sum_i(\alpha_i-z_i)\ge0$ by strong subadditivity.

For each of $B,BR,A$, denote by $M_B,M_{BR},M_A$ the total
drops in its average entropy during Bob's instruments, with
$A$ denoting Alice's then remaining memory. In particular
$$
                M_B\ge M_{BR}\ge M_A\ge0 .                    \tag{3}
$$
Indeed, at each fixed parent the drops equal the Holevo
information of Bob's outcome on $RAE, AE, A$ respectively,
using purity on each branch and preservation of the average
on untouched systems. Tracing out subsystems cannot increase
this information. This comparison does not charge merely the
number of feedback bits. Include a final decoding step for Bob.

Let $S_f$ denote the terminal averages, $\mathcal D$ the
delivered indices and $\mathcal E$ the erased ones. Entropy
changes on removing $C$ from Alice and adding it on delivery
give the identities
$$
 \begin{aligned}
 \sum_{\mathcal D}x_i&=S_f(B)+M_B,\\
 \sum_{\mathcal D}\alpha_i&=S_f(BR)-k+M_{BR},\\
 \sum_i z_i&=S_f(A)-k+M_A .
 \end{aligned}                                                \tag{4}
$$
We have $S_f(B)-S_f(BR)\ge k-b(d)$. To see this, first
discard side information including the refined history, which
can only reduce coherent information by strong subadditivity.
Then twirl the actual reference and designated output by
conjugate Pauli pairs. This leaves overlap unchanged and
cannot increase coherent information, by convexity and local
unitary invariance. The resulting state is Bell diagonal:
Pauli signs distinguish the Bell basis. Its output is maximally
mixed and its joint entropy is at most $b(d)$ by grouping
the target versus the other $4^k-1$ outcomes. This proof
does not require maximal mixing of the reference conditional
on a receiver outcome.

\newpage

For delivery, $g_i\ge x_i-\alpha_i$. Subtracting the first
two lines of (4) gives the first part of (2), with extra
nonnegative terms $M_B-M_{BR}$ and
$\sum_{\mathcal D} I(C:B)$.
For erasure, subtract the second line from the third plus $U$:
$$
 \begin{aligned}
  \sum_{\mathcal E}g_i
     &\le|\mathcal E|-\sum_{\mathcal E}\alpha_i\\
     &=|\mathcal E|-S_f(A)-M_A-U+S_f(BR)+M_{BR}\\
     &\le n-k+b(d)-S_f(A)-M_A-U-(M_B-M_{BR}),
 \end{aligned}
$$
using $S_f(B)\le|\mathcal D|-M_B$. This proves the lemma.

## 4. Fluctuations at the upper bound

Define the martingale and its predictable variance
$$
    L_j=\sum_{i\le j}(D_i-s)g_i,\qquad
    V_j=ps\sum_{i\le j}g_i^2 .
$$

Weight (2) by $p$ on deliveries and $-s$ on erasures to get
$$
 b(d)\ge[(1+p)k-sn-L_n]_+,\qquad
 s\sum_i g_i\ge 2k-b(d)-L_n.                                 \tag{5}
$$
In particular the expectation of the first bound recovers
the upper rate $a=s/(1+p)$ of [2].

For fixed $r$ and $k=an+r\sqrt n+o(\sqrt n)$ we claim
$$
 \liminf\sqrt n\,\epsilon\ \ge\
 \frac1{2a}\mathbb E[((1+p)r-\sigma G)_+],\qquad
                  \sigma=\frac{2\sqrt{ps}}{1+p}.             \tag{6}
$$
It is enough to work along a subsequence realizing a finite
liminf. Then $\mathbb E b\le1+2k\epsilon=O(\sqrt n)$,
so $b/n\to0$ in probability. Also $L_n/n\to0$ in mean
square by bounded increments. By (5) and Cauchy–Schwarz
$$
 \frac1n\sum_i g_i\ \ge\ \frac{2}{1+p}-o_{\Pr}(1),\qquad
                 V_n/n\ge\sigma^2-o_{\Pr}(1).                 \tag{7}
$$
The variance need not converge to $\sigma^2$. The next step
uses only this one-sided bound and convexity.


\newpage

Fix $0<v<\sigma^2$. Stop $L$ when $V_j$ first reaches $nv$,
or at $n$ if this never happens. Denote the stopping time
by $\tau$. For $\varphi(x)=(c-x)_+$, conditional Jensen gives
$\mathbb E\varphi(L_n/\sqrt n)\ge
\mathbb E\varphi(L_\tau/\sqrt n)$. The stopped variable divided
by $\sqrt n$ converges in law to $\sqrt v G$. Here are
details, since treating the adaptive weights as independent
of the flag string would not be justified.

Let $\xi_j$ be the stopped increments divided by $\sqrt n$,
$w_j$ their conditional variances and
$W_j=\sum_{i\le j}w_i$. We have $|\xi_j|\le2/\sqrt n$,
$W_n\le v+4/n$ and $W_n\to v$ in probability by (7).
For fixed real $t$, Taylor expansion gives
$$
 \mathbb E[\exp(it\xi_j+t^2 w_j/2)\mid D_{<j}]
                                  =1+O_t(n^{-3/2}).
$$
The partial products are bounded in modulus by
$\exp(t^2(v+4/n)/2)$. Telescoping their expectations gives
$\mathbb E\exp(it L_\tau/\sqrt n+t^2W_n/2)=1+O_t(n^{-1/2})$.
Replace $W_n$ by $v$ by bounded convergence in probability
to get the claimed Gaussian characteristic function. Bounded
second moments give uniform integrability of the positive
parts.

In (5), take expectations and use Jensen at the stopping time
with $c=((1+p)k-sn)/\sqrt n\to(1+p)r$. Thus
$$
 \liminf\frac{1+2k\epsilon}{\sqrt n}
               \ge\mathbb E[((1+p)r-\sqrt v G)_+] .
$$
Taking $v\uparrow\sigma^2$ proves (6). For $p=1/2$ we have
$a=1/3,\ \sigma=2/3$, yielding (1).

**Check on near equality.** At $p=1/2$ the stronger record
bounds in §3 give
$$
 n-3k+2\mathbb E b\ge
 \mathbb E\left[S_f(A)+M_A+U+2(M_B-M_{BR})
                      +\sum_{\mathcal D} I(C:B)\right].
$$
Thus approaching rate $1/3$ with vanishing error requires
all these terms to be sublinear in expectation. This condition
does not show that such protocols exist.

\newpage

## 5. A reliability bound below the ceiling

At $p=1/2$, let $k/n\to R_0\in(0,1/3)$. Then any protocol
sequence satisfies
$$
 \limsup_n -n^{-1}\ln\epsilon
     \ \le\ D_{\rm bin}\left(\frac{1-R_0}{1+R_0}
                                     \,\middle\|\,\frac12\right),  \tag{8}
$$
using natural logarithms for probability exponents. Indeed,
run the same maps on a channel with erasure probability
$p'>(1-R_0)/(1+R_0)$, $p'<1$. Since the flags alone change
law, the conditional error function remains the same. The
first part of (5), in expectation under the new law, gives
$$
      1+2k\mathbb E_{p'} e\ge(1+p')k-(1-p')n .
$$
Hence $\mathbb E_{p'} e$ is bounded away from zero. Under
the new law the log likelihood ratio to the half-erasure
law divided by $n$ converges in probability to
$D_{\rm bin}(p'\|1/2)$ by the law of large numbers. Restrict
to records where this ratio per use is at most the limit
plus any fixed positive slack. The restricted expectation
of $e$ still stays positive in the limit, so changing back to
the original law gives (8) upon sending the slack to zero
and decreasing $p'$ to the threshold. This part is a change
of measure using the known capacity bound.

## 6. A model allowing hybrid coherent packets

We now return to $p=1/2$. The restriction here is on the
protocol architecture, not the particular parity checks,
repetition pattern or decoding algorithm. It is motivated by
the two protocols of [2, Eqs. (2)–(5)] and coherent
teleportation [3].

Use a bank of perfect Bell pairs, initially empty. A generation
attempt sends half of a new pair, adding one pair to the bank
on delivery and retaining nothing on erasure. Process the
logical input in disjoint batches. A batch of $j$ logical
qubits uses $j$ bank pairs for coherent teleportation. On the
maximally entangled test input the joint state is, up to
phase conventions,
$$
        2^{-j}\sum_{x\in\{0,1\}^{2j}}
                |x\rangle_A (I_R\otimes P_x)|\Phi_{2^j}\rangle_{RB},
                                                               \tag{9}
$$
where $P_x$ are the $j$-qubit Paulis modulo phases. Alice
keeps the control $x$ coherently until transmission of the
batch packets is finished.

\newpage

The packet types are as follows.

- A **plain** attempt sends a fresh computational qubit
  $|f(x)\rangle$ for an arbitrary Boolean function $f$.
- A **dense** attempt spends one more bank pair. Alice sends
  her half after applying the Pauli labeled by two arbitrary
  Boolean functions of $x$. On delivery Bob holds the full
  Bell label; on loss only his half.
- Generation attempts as above can also be interleaved.

All batch sizes and boundaries, packet choices, bank credits
and abort decisions depend only on earlier erasure flags and
independent coins. In particular functions may change after
every loss or success. We can fix the coins. The header schedule
is not a source of forward communication. Within a batch Bob
can defer processing to the end, since no feedback other than
flags is used.

At the end of each batch the parties can apply local processing,
including feedback from Bob to Alice but no forward communication,
to return a stipulated number of **exact** Bell pairs to the
bank and produce the batch output. The decoder can be arbitrary.
Only the bank and schedule pass between batches: completed
outputs are frozen, other work registers are discarded, and
unused bank pairs are set aside. There is no advance credit for
expected recycling. We may require unused channel slots to be
filled with generation attempts. On abort the protocol outputs
a fixed state for the whole input, of overlap $4^{-k}$.
This convention prevents postselection from being counted as
transmission.

We prove both a converse for this model and a direct
construction in it. In particular it contains the repetition
and dense attempts of [2], without assuming a free initial
supply. Variable or approximate entanglement banks with
arbitrary quantum side registers, encodings changing the
control in (9), and general feedback-dependent encoders are
not covered by the packet converse.


## 7. Two deterministic constraints on each completed path

Fix a flag path with no abort. Let $d$ be the total number
of dense attempts, $d_s,d_e$ the numbers delivered and erased,
$g_s$ the number of successful generation attempts and $p_s$
the number of delivered plain packets. Here these are counts,
not probabilities. Concatenate the teleportation labels into
$X$ uniform on $4^k$ strings. Let $Y(X)$ consist of all
delivered plain and dense labels; let $Z(X)$ consist only
of the erased **plain** labels.

\newpage

**Constraint 1: decoding.** The conditional overlap satisfies
$$
            F_{\rm path}\le|\operatorname{im}Y|/4^k
                               \le 2^{p_s+2d_s-2k}.            \tag{10}
$$
In a batch, tracing out Alice's control leaves a uniform Pauli
mixture. Given the delivered labels, Bob's extra halves of
erased dense packets are independent maximally mixed qubits,
since the other halves were erased. Thus he can at best use
a channel $\Lambda_y$ on the encrypted register for each label
record $y$ (fixed ancillas absorbed). Alice's local actions
with only backward communication cannot alter the marginal
output of Bob and the reference by no-signalling. For any
trace-preserving decoder, the sum of overlaps for *all*
$4^j$ Pauli inputs with this same decoder is one. Indeed
the Bell projectors sum to $I$ and
$$
 \langle\Phi_{2^j}|(I\otimes\Lambda_y(I))|\Phi_{2^j}\rangle
                  =2^{-j}\operatorname{Tr}\Lambda_y(I)=1 .
$$
The sum over a fiber is at most this value. Sum over records
and divide by $4^j$. The batches multiply because on the
fixed schedule the starting pairs are pure, independent of
previous outputs, and no other memory is passed. Equivalently
the bound counts at most one correctly guessed full label
per record. This proves (10).

**Constraint 2: recycling.** The erased plain image obeys
$$
                    \log_2|\operatorname{im} Z|\le k-d+g_s.   \tag{11}
$$
To see this, measure just the lost plain qubits in the
computational basis. This is an analysis of the environment;
its results are not given to the protocol. In a batch of
$j$ qubits, conditioning on any nonempty leakage fiber leaves
Schmidt rank at most the fiber size across Alice versus
everything else, excluding the untouched bank and generation
resources. For each fixed control $x$ Alice has one vector and
all emitted systems are on the other side.


If the batch returns $r$ exact pairs, their unconditioned
marginal given this flag path is pure. Thus they remain
perfect on each positive-probability refinement, including
the leakage measurement and individual outcomes of local
operations. A product Kraus branch cannot increase Schmidt
rank. Purifying local operations or retaining discarded
systems on their respective sides shows that every nonempty
fiber therefore has size at least $2^r$.

\newpage

The batch leakage image has size at most $2^{2j-r}$.
Multiplication over batches and the bank inequality
$k+d\le g_s+\sum r$ give (11). No rank assumption about
the functions of $x$ is used. We have not counted a dense
loss as an ordinary leaked label: its environment is quantum.

## 8. An exponential counting bound for adaptive functions

Fix the coins. In the probability argument sample the entire
uniform label string $X$ independently of all flags before
starting. Interpret each plain function as a function of that
string. After abort only generation is needed for padding.
The schedule is adapted to past flags, so the functions used
on a path do not depend on the realized label. In the analytic
filtration reveal the values of **all plain** functions so
far, even erased ones, but no dense values. At a plain step
$i$ write
$$
 h_i=-\log_2 \Pr\{f_i(X)=x_i\mid
              \text{past flags and past plain values}\}
$$
evaluated at $x_i=f_i(X)$; set $h_i=0$ otherwise. This
surprise is evaluated before the current independent flag.
The sum $J=\sum_i h_i$ is the surprise of the **full plain
record** under a uniform label on the resulting flag path,
by the chain rule. Indeed fixing the future flags does not
affect any prefix law given its earlier flags.

For every fixed $\gamma>0$, except with probability
exponentially small in $n$ over flags and labels,
$$
                  \sum_i(2D_i-1)h_i\le\gamma n.               \tag{12}
$$
While $h_i$ is unbounded uniformly in $k$, conditional on
the past it is the surprise of a binary outcome. For
$0\le t\le1/2$ the conditional moment of $2^{t(2D_i-1)h_i}$
is
$$
     \tfrac12\sum_{a:p_a>0}(p_a^{1-t}+p_a^{1+t})
                                      \le \exp(Ct^2),
$$
where $p_a$ are the two probabilities. This follows by Taylor
expansion at zero, since $u^{1/2}(\ln u)^2$ is bounded on
$(0,1]$. The nonplain moment is one. Iterating and choosing
a sufficiently small fixed $t>0$ proves (12).


\newpage

**Surprise on erased packets.** On a fixed completed path,
write $r(z)=\Pr[Z(X)=z]$. The following two inequalities
each fail with probability at most $2^{-u}$, $u>0$:
$$
 \sum_{i:D_i=0}h_i\le -\log_2 r(Z)+u,\qquad
       -\log_2 r(Z)\le\log_2|\operatorname{im}Z|+u.            \tag{13}
$$
The second is counting. For the first, fix a nonempty erased
plain record $z$. For each compatible full plain record $w$,
its probability equals $2^{-\sum_{D_i=0}h_i}$ times the
product of the **delivered** plain conditional probabilities.
Those latter products sum to at most one over compatible $w$:
follow the conditional binary tree, forcing the erased values
to be those of $z$ without charging probability and branching
with normalized probabilities at delivered steps. Drop
impossible prefixes. On a violation, the first factor is
less than $2^{-u}r(z)$. Summing over $w$ and then $z$ proves
the claim. This accounts for side information from earlier
delivered values even when packet order is interleaved.

Combining (11)–(13) with $u=\gamma n$ gives, outside an
exponentially small joint event on completed paths,
$$
         J\le 2\sum_{D_i=0}h_i+\gamma n
                 \le 2(k-d+g_s)+5\gamma n .                   \tag{14}
$$
For any fixed such path, the number of plain records
satisfying this last ceiling is at most $2^{2(k-d+g_s)+5\gamma n}$
because each has probability at least the reciprocal.
Each can yield at most $2^{2d_s}$ different delivered records
when dense packets are included.

**Splitting paths.** Suppose $k\ge(1/4+\delta)n$ and choose
$0<\gamma<\delta/4$. For paths with
$d_e>g_s+3\gamma n$, choose one label representative per
delivered record in (10). The fraction of labels represented
and satisfying (14) is at most
$$
        2^{2(k-d+g_s)+5\gamma n+2d_s-2k}<2^{-\gamma n}.
$$
Representatives violating (14) cost at most the probability
of its failure, exponentially small after averaging. One may
equally count records having some good representative and then
those having none.

\newpage

On the remaining completed paths, except for exponentially
small probability, we have
$$
       p_s+d_s+g_s\le n/2+\gamma n,\qquad d_s-d_e\le\gamma n .
$$
The first is a fair coin tail and the second the same bounded
martingale estimate with the predictable dense indicator.
Thus $d_s\le g_s+4\gamma n$ and
$p_s+2d_s\le n/2+5\gamma n$. By (10) the overlap is at most
$2^{-(2\delta-5\gamma)n}$. Abort contributes at most $4^{-k}$.
All constants are uniform over coins and schedules, proving
the exponential converse in Theorem 2.

## 9. A finite-length protocol from an empty bank

We include the resource and error analysis to show that the
model really attains the lower endpoint in [2]. Use just
single-qubit batches and the plain repetition of [2,
Eq. (3)]. For fixed $0<R_0<1/4$ take $k=\lfloor R_0 n\rfloor$.
Spend the first $l=\lfloor(1-4R_0)n/2\rfloor$ slots generating
Bell pairs. Spend one pair at the start of each batch and
repeat each of the two control bits until received, using
fresh coherent copies.

On both deliveries Bob corrects the Pauli on the data qubit
coherently. The data and its reference factor from the two
control states. For a bit erased $a$ times before success,
the corresponding control state is
$$
               (|00\rangle_{AB}|0\rangle_E^{\otimes a}
                +|11\rangle_{AB}|1\rangle_E^{\otimes a})/\sqrt2 .
$$
It gives one perfect bank pair when $a=0$; otherwise discard
it. Thus the net bank change per batch is the number of
first-attempt successes minus one.

Couple the schedule to unbounded independent fair attempts,
declaring abort upon insufficient bank at a batch start or
insufficient slots. The following union bound does not assume
independence between the walk and its duration.


1. The initial bank is below $l/4$ with exponentially small
   probability by binomial concentration.
2. In the unbounded schedule the first-attempt indicators
   for the $2k$ bits are independent fair bits. At batch
   boundary $j$ the cumulative change is
   $\operatorname{Bin}(2j,1/2)-j$. If the initial bank is
   at least $l/4$, running out requires a downward deviation
   at least $l/4$ at some boundary. Hoeffding's inequality
   and a union bound give probability at most
   $k\exp(-l^2/(16k))$ for $k\ge1$.
3. In $n-l$ post-generation slots the number of successes
   is binomial of mean $(n-l)/2$, larger than $2k$ by a
   linear margin. Thus the time shortage probability is
   exponentially small too.

Padding any unused transmissions gives a trace-preserving
protocol. The infidelity is at most the abort probability,
completing the proof.

\newpage

## 10. A reproducible finite channel

For $n=12$, $k=2$, $l=2$ in §9, use replacement by
$|00\rangle$ on any abort, including after partial progress.
There are $4096$ equiprobable flag paths. Write
$T_j=\sum_{a=4}^j\binom ja$. With two initial pairs only
the four delivery requirement remains, giving $T_{10}=848$
successful paths. With one initial pair the first batch must
recover at least one ebit. Among the $T_{10}$ suffixes the
bad ones have a failure before the first success and again
between the first and second successes. Removing one leading
failure in each of these two runs is a bijection to length-eight
strings with at least four successes. Thus the total number
completed is $T_{10}+2(T_{10}-T_8)=2218$. With
$w=2218/4096$ the induced channel has the five Kraus operators
$$
             \sqrt w\,I_4,\qquad
             \sqrt{1-w}|00\rangle\langle j|,\quad 0\le j<4 .
$$
The infidelity is $(1-w)(1-1/16)=14085/32768$. The file
`submission/channel.json` is tested with [1]'s candidate
program, which checks trace preservation and the all-erasure
floor. Implementability uses the construction, not that test.

## 11. Checks on interpretation

A one-batch hybrid illustrates the tradeoff. Spend one ebit
on teleportation and one on a dense attempt. On delivery,
recover two control pairs after correction. On erasure,
repeat the two labels by plain packets. When Bob finally
has the labels he can also undo the Pauli on his half of the
erased dense pair, using transposition across the Bell state
and accounting for the known Pauli phase. This leaves the
dense loss independent of the labels. On this fallback the
expected number of recoverable first-attempt pairs is one.
Hence the hybrid averages three data attempts and half a
pair of net deficit, costing one more channel use on average
to replenish. The packet converse is not based on this
example: it allows arbitrary Boolean packet maps and feedback
switching on flags.


For either pure repetition scheme, when a bit has been
erased and then received the leaked bit is a duplicate of
the delivered one. Counting its full information twice as
independent information would invalidate a converse. On the
other hand a lost dense half is not itself a two-bit leakage.
These are reasons for working with fibers and conditional
surprises in (11)–(14).

The unrestricted proof needs neither a Bell-pair bank nor a
restriction on how Bob measures. It refines the known
martingale argument with record-level infidelity bounds and a
stopped variance calculation. A positive inverse-square-root
error floor still permits vanishing error, and gives no
strict reduction of the asymptotic $1/3$ ceiling.

\newpage

## References

1. Q. Qian, [Physics Commons PC-90306, proposal #2942](https://github.com/OpenRSI-Foundation/physics-commons/issues/2942) and [calibration program](https://github.com/QingyunQian/OpenProblemHunter/blob/50ffd7acec190a02f4d8d46ae61e3d440b2b9e3d/proposals/half-erasure-channel-classical-feedback/verify.py).

2. D. Leung, J. Lim and P. Shor, [On the Capacity of Erasure Channel Assisted by Back Classical Communication](https://arxiv.org/pdf/0710.5943v4), Eqs. (2)–(6), Lemma 1 and Theorem 2.

3. A. Harrow, [Coherent Communication of Classical Messages](https://arxiv.org/pdf/quant-ph/0307091v3), coherent teleportation and super-dense coding.
