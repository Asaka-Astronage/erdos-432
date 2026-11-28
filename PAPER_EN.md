# Pairwise coprime sumsets of size $x^{1-o(1)}$ along a subsequence

**Abstract.** Given any function $\omega(x)\to\infty$, we construct two infinite sets of positive integers $A,B$ such that sums at different positions in $A\times B$ are coprime and $|(A+B)\cap[1,x]|\ge x/(\log x)^{\omega(x)}$ for arbitrarily large $x$. The elements of $B$ are odd squares. The proof uses the grouped Maynard sieve of Tao and Ziegler and a congruence condition which also protects intersections with columns chosen later. We derive the needed sieve estimates for a prescribed residue class directly from the theorems of Polymath8b. This avoids an inconsistent normalization in both editions of the paper of Tao and Ziegler.

## 1. Statement and related work

Write $\mathbb N=\{1,2,\ldots\}$, let $\mathbb P$ denote the primes, and put $S_{A,B}(x)=|(A+B)\cap[1,x]|$. All logarithms are natural. In Erdős problem #432, Straus asked how dense an infinite sumset can be when its distinct elements are pairwise coprime. We impose the stronger condition on **positions**. It also makes all sums distinct, since each sum is at least two. Assigning a prime divisor to each sum gives the upper bound $S_{A,B}(x)\le\pi(x)$. [Erdős and Graham, *Old and New Problems and Results in Combinatorial Number Theory*, p. 85](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf)

**Theorem 1.** For every pair of real-valued functions $\omega,g$ tending to infinity, there exist infinite $A,B\subset\mathbb N$ and a strictly increasing sequence $x_j\to\infty$ such that

$$
\gcd(a+b,a'+b')=1\quad ((a,b)\ne(a',b')\text{ in }A\times B),\qquad
S_{A,B}(x_j)\ge\frac{x_j}{(\log x_j)^{\omega(x_j)}}. \tag{1}
$$

One may take $B$ to consist of odd squares, with $|B\cap[1,x]|\le g(x)$ for all sufficiently large $x$ and $|B\cap[1,x_j]|=j$. The first column alone supplies the count in (1).

**Corollary.** A single pair $A,B$ satisfies $\limsup_{x\to\infty}\log S_{A,B}(x)/\log x=1$. Indeed, choose $\omega(x)=\log\log x$ for large $x$. The logarithmic loss in (1) is then $(\log\log x)^2=o(\log x)$, and $S_{A,B}(x)\le x$. For this pair each fixed power $x^c$, $0<c<1$, is attained as a lower bound along a subsequence.

Pomerance, Sárközy and Stewart give finite $A,B\subset[1,N]$ with $A+B\subset\mathbb P$ and both sizes at least $\lfloor(1-\varepsilon)\log N/\log\log N\rfloor$, for fixed $0<\varepsilon<1$ and sufficiently large $N$. Tao and Ziegler's Theorem 1.5 and Corollary 1.6 give infinite sequences with prime sums in one index order. Their proof allows the shifts to be odd squares and supplies the grouping and compactness argument used below. Here coprimality is required on both halves of the grid. [Pomerance–Sárközy–Stewart, *On divisors of sums of integers. III*, §6, remarks after Theorem 6](https://math.dartmouth.edu/~carlp/PDF/paper68.pdf#page=13) · [Tao–Ziegler, *Infinite partial sumsets in the primes*, §§1, 3–5](https://doi.org/10.1007/s11854-023-0323-y)

Lee's manuscript gives an unconditional subsequence bound for each prescribed $F(x)=x^{o(1)}$ and a uniform lower bound of order $(\log x/\log\log x)^2$. Under the quantitative Hardy–Littlewood conjecture for fixed prime tuples, Lee obtains the right-hand side of (1) with every entry prime. Davis's research note obtains each prescribed subpolynomial lower bound at **all** sufficiently large scales in one coprime grid. Our sets can depend on $\omega$ and $g$, and the proof gives no bound on the gaps between the scales $x_j$. The theorem gives a subsequence lower bound for Straus's question. [S. Lee, *On the Density of Pairwise Coprime Sumsets*, introduction and final section](https://raw.githubusercontent.com/lsngchl/Erdos432/main/2026-06-23_Erdos432.tex) · [C. Davis, *Straus’s coprime sumset problem*](https://itsdavis.com/solved-conjectures/docs/research-results/straus-coprime-sumset/)

Davis also compares the optimal finite grid at each fixed width and cutoff with the most frequent prime difference pattern. For a single infinite grid each side has counting function $O_{A,B,k}(x/(\log x)^k)$ for every fixed $k$. Hence along any subsequence with $S_{A,B}(x)\ge x/(\log x)^C$ for fixed $C$, each side must exceed every fixed power of $\log x$. Indeed, multiply the two side counts to bound $S_{A,B}(x)$ and use the upper bound for the other side with arbitrarily large $k$. In (1) the loss exponent tends to infinity. [Davis, *Fixed-width coprime grids and prime difference patterns*](https://itsdavis.com/solved-conjectures/docs/research-results/straus-coprime-sumset/prime-patterns/)

## 2. Adding an odd-square column

Call $a$ a row and $h$ a column. When a block of rows is chosen, its intersections with the selected old columns will be distinct primes. When a column is added later, its intersections with those same rows can be composite. We protect these later entries by maintaining an available square residue modulo every prime.

Let $Q_p$ be the image of the odd squares modulo $p$. Thus $Q_2=\{1\}$ and, for odd $p$, $Q_p$ is the set of all squares including zero, of size $(p+1)/2$. For a finite set $R$ of candidate rows maintain

$$
\text{for every prime }p\text{ there is }q_p\in Q_p
\text{ with }r+q_p\ne0\bmod p\text{ for all }r\in R. \tag{2}
$$

**Column lemma.** If $R$ satisfies (2) and $H$ is the finite set of existing columns, one can add an arbitrarily large odd square $h$ such that every entry in $R+h$ is coprime to every entry in $R+H$, and the entries in $R+h$ are pairwise coprime.

**Proof.** Collect the prime divisors of the old entries and of the nonzero differences $r-r'$ in a finite set. For each such prime prescribe a square root of $q_p$ from (2). The Chinese remainder theorem (CRT), including odd parity, gives arbitrarily large odd integers $t$ with these residues. Set $h=t^2$. A prime common to a new and an old entry belongs to the collected set. A prime common to two new entries divides their row difference and also belongs to it. The choice of $t$ excludes both possibilities. The lemma requires no coprimality among the old candidate entries. $\square$

## 3. The sieve in a prescribed residue class

### 3.1. Sources and conventions

Fix a finite stage $I$. The disjoint groups $H_i$ consist of $J_i=2^{2^i}$ distinct odd squares, $1\le i\le I$. Put $H=\bigcup_{i\le I}H_i$, $k=|H|$ and $\theta_i=2^{-i}$. The tuple is admissible, since $H\bmod p\subset Q_p$ misses a class for every prime. Throughout this section only $N$ tends to infinity. Set

$$
z=\log\log\log N,\qquad W=\prod_{p\le z}p,\qquad
\mathcal B=\frac{\varphi(W)}W\log N,\qquad K_N=\frac{N}{W}\mathcal B^{-k}.
$$

Call $b\bmod W$ admissible when $(b+h,W)=1$ for all $h\in H$.

Tao–Ziegler Proposition 3.1 gives an existential probability measure for fixed admissible shifts in groups of sizes $J_i\ge2$ and positive $\theta_i$ with $\sum_i\theta_i\le1$. Its conclusions concern one prime and two primes from the same group. The choice of $b$, the divisor coefficients and the total mass needed below belong to their **§4 construction**. In arXiv v4, pp. 8–9, and in the journal, pp. 383–384, (4.3) uses the derivatives of the tensor factors of (4.1). The definition immediately following it is $I(F)=\int F$. In each summand of (4.1) double one factor. This doubles $F$ and every coefficient, hence quadruples the left side of (4.4), but only doubles its proposed main term. A nonzero nonnegative product makes that main term positive. To test the derivatives separately, take one product of nonnegative smooth factors constant and positive near zero with small supports. At a prime coordinate the only divisors are $1$ and the prime. The printed derivative vanishes at both arguments, yet the marginal in (4.5) is positive. We use the standard convention below. [Tao–Ziegler, arXiv v4, §§3–4](https://arxiv.org/pdf/2301.10303v4#page=8) · [journal edition, pp. 383–384](https://par.nsf.gov/servlets/purl/10527571#page=9)

Here are the arithmetic inputs, with the conventions affecting uniformity. For a smooth, compactly supported function $v$ on $[0,\infty)$ let $s(v)=\sup\operatorname{supp}v$ (zero factors may be discarded) and

$$
\Lambda_v(m)=\sum_{d\mid m}\mu(d)v(\log d/\log N),\qquad
\vartheta(m)=\mathbf1_{\mathbb P}(m)\log m .
$$

* **Polymath8b, Theorem 3.6(i), (27), (29)–(30).** For a fixed admissible tuple of $k\ge1$ distinct shifts, fixed smooth compactly supported $u_h,v_h$, and any admissible $b$, sum $\prod_h\Lambda_{u_h}(n+h)\Lambda_{v_h}(n+h)$ over $N\le n\le2N$, $n\equiv b\bmod W$. If $\sum_h(s(u_h)+s(v_h))<1$, the sum is $K_N(\prod_h\int_0^1 u_h'v_h'+o(1))$.
* **Polymath8b, Theorem 3.5(i), (23), (26), and Theorem 2.3.** For $k\ge2$, distinguish a coordinate $r$. Insert $\vartheta(n+r)$ in place of its two divisor factors. Assume $\mathrm{EH}[\xi]$ and $\sum_{h\ne r}(s(u_h)+s(v_h))<\xi$. The sum is $(N/\varphi(W))\mathcal B^{1-k}(\prod_{h\ne r}\int_0^1u_h'v_h'+o(1))$. Theorem 2.3 gives $\mathrm{EH}[\xi]$ unconditionally for every fixed $0<\xi<1/2$. We use $\xi=9/20$. [Polymath, *Variants of the Selberg sieve*, §§2–3](https://arxiv.org/pdf/1407.4897v4#page=11)

In both theorems $b$ is subject just to the displayed coprimalities. In §1.2 quantities may vary with $x=N$ unless fixed, and an $o(1)$ may depend on “any fixed parameters present”. There is a direct check in the proofs. Once $z$ exceeds all shift differences in absolute value, the surviving least common multiples $[d_h,e_h]$ are mutually coprime and coprime to $W$. In §4.1 CRT gives $N/(W\prod_h[d_h,e_h])+O(1)$ with an absolute rounding error at every origin. In §4.2, (45) and the estimate following it, the error is bounded using a supremum of prime discrepancies over **all primitive classes** modulo $W\prod_{h\ne r}[d_h,e_h]$. The class of $n+r$ is primitive by the conditions on $b$ and the shift differences. Neither main term depends on $b$. Thus the errors tend to zero even after taking the supremum over admissible $b=b(N)$. Their rate can depend on $k,H$, the fixed functions, and the support margin. [Polymath, §§1.2, 4.1–4.2](https://arxiv.org/html/1407.4897v4#S4)

Banks–Freiberg–Maynard (BFM), §4.2, uses coefficients (4.22) made from undifferentiated factors and a variational function made from their derivatives. Lemma 4.5(iii) bounds the two-prime mass by $(4+O(\delta))(N/W)\mathcal B^{-k}L_k(F)$ **in its own setup**. There $k,\delta,\epsilon$ are fixed, $2\delta+2\epsilon<1/2$, $w=\epsilon\log N$, and $W$ omits primes dividing the exceptional factor $Z_{N^{4\epsilon}}$. The setup requires admissible shifts in $[0,N]$ whose differences have prime divisors at most $w$, fixed smooth nonnegative coefficient factors with support budget $\delta$ per tensor, a symmetric variational function, and (4.19), $(\prod_h(b+h),W)=1$. The coefficients also exclude $Z_{N^{4\epsilon}}$. Their parent Theorem 4.3 uses the equal-size partitions (4.18). These partitions do not enter the mass calculation. The §4.2 preamble also mentions $\delta>2\epsilon$ for a part (iii), with an inconsistent lemma number. One may impose this extra inequality throughout the comparison.

The introduction to §4.2 allows constants to depend on “any fixed quantity”. In the proof of 4.5(i) the CRT error is absolute, in (ii) $E(N;q)$ is a maximum over primitive classes, and (iii) uses that same estimate. This verifies freedom in $b$ for **their** modulus. Lemma 4.6, for fixed $0<\rho<1$ and the §4.2 parameters, constructs a symmetric test function with one- and two-coordinate integral ratios on the scales $\rho\delta\log k/k$ and $(\rho\delta\log k/k)^2$, respectively (lower and upper bounds with relative errors $O((\log k)^{-1/2})$). Its integrals contain no $b$. Below we transfer the majorization argument of 4.5(iii) to our modulus and prove the coarse, dimension-uniform part of 4.6 that we need. [BFM, *On limit points of the sequence of normalized prime gaps*, (4.15)–(4.22), §4.2](https://arxiv.org/html/1404.5094v2#S4.SS2)

### 3.2. Total mass and prime marginals for the same weight

Write $\sigma=1/10$. Let $F=\sum_\alpha\prod_{h\in H} f_{\alpha h}(t_h)$ be a nonzero finite tensor sum of real smooth compactly supported factors on the half-line, with $\sum_h s(f_{\alpha h})\le\sigma$ in each summand. For $T\subseteq H$, write $M_TF=\int F\prod_{h\in T}dt_h$ and $V_T(F)=\int(M_TF)^2$, integrating the remaining coordinates over the positive orthant. In particular $V_\varnothing=\int F^2$. Define

$$
g_{\alpha h}(t)=\int_t^\infty f_{\alpha h}(u)\,du,\qquad
w(n)=\mathbf1_{\{N\le n\le2N,\ n\equiv b\bmod W\}}
\left(\sum_\alpha\prod_h\Lambda_{g_{\alpha h}}(n+h)\right)^2. \tag{3}
$$

Equivalently, the coefficient of the tuple of divisors $d_h\mid n+h$ inside the square is

$$
\lambda_{\mathbf d}=\left(\prod_h\mu(d_h)\right)
\sum_\alpha\prod_h g_{\alpha h}(\log d_h/\log N).
$$

The antiderivatives have $g'=-f$ and do not increase the right endpoint of a support. The global sign $(-1)^k$ in the mixed derivative disappears on squaring. Let $Z=\sum_n w(n)$.

1. **Mass.** Expand the square into pairs $\alpha,\beta$. The doubled support budget is $\le2\sigma<1$. Theorem 3.6(i) gives $Z/K_N=\sum_{\alpha,\beta}\prod_h\int f_{\alpha h}f_{\beta h}+o(1)=V_\varnothing(F)+o(1)$. In particular $Z>0$ for all sufficiently large $N$.
2. **One prime.** On $n+r\in\mathbb P$ the factor $\Lambda_{g_{\alpha r}}(n+r)$ equals $g_{\alpha r}(0)=\int f_{\alpha r}$, since $n+r>N$. Expand the square with these constants and use Theorem 3.5(i) at $r$, with doubled budget $\le2\sigma<9/20$. The resulting constant is $\sum_{\alpha,\beta}g_{\alpha r}(0)g_{\beta r}(0)\prod_{h\ne r}\int f_{\alpha h}f_{\beta h}=V_{\{r\}}(F)$. On the interval $\log(n+r)/\log N=1+O_H(1/\log N)$, and the original square is nonnegative. Thus one can remove the prime logarithm after summing. Since $(N/\varphi(W))\mathcal B^{1-k}/\log N=K_N$, the prime mass divided by $K_N$ is $V_{\{r\}}(F)+o(1)$.
3. **Two primes.** Fix once and for all a smooth $G$ supported on $[0,\sigma]$ with $G(0)=1$, and set $C_G=\int(G')^2$. For $s\ne r$, replace $g_{\alpha s}$ in (3) by $g_{\alpha s}(0)G$, obtaining $\widetilde w$. At $n+s$ prime the two squares agree, and elsewhere $\widetilde w\ge0$. Hence $\mathbf1_{\mathbb P}(n+s)w(n)\le\widetilde w(n)$. Its variational function is $-G'(t_s)M_{\{s\}}F$. Apply step 2 to this square at $r$. The doubled support budget is now $\le2(\sigma+\sigma)=2/5<9/20$. Its one-prime constant is $C_G V_{\{r,s\}}(F)$ by Fubini. The original two-prime mass divided by $K_N$ is therefore at most $C_G V_{\{r,s\}}(F)+o(1)$. This proves the required version of the BFM majorization without changing $W$ or assuming full permutation symmetry of $F$.

All three errors are additive and uniform in admissible $b$. Only finitely many summands and coordinates occur before $N\to\infty$.

### 3.3. Absolute constants across groups

The following construction gives the part of BFM Lemma 4.6 needed here. For every $d\ge2$ there is a nonnegative finite tensor sum $F_d$ with budget $\sigma$ per summand such that, for every $r\ne s$,

$$
\frac{V_{\{r\}}(F_d)}{V_\varnothing(F_d)}\gg\frac{\log d}{d},
\qquad
\frac{V_{\{r,s\}}(F_d)}{V_\varnothing(F_d)}\ll\left(\frac{\log d}{d}\right)^2. \tag{4}
$$

Here the constants are numerical. To see this, put $a=\sigma/(128d\log(2d))$, $T=\sqrt d$, and $u(t)=\chi(t/(aT))/(1+t/a)$ with a fixed smooth $0\le\chi\le1$, equal to one on $[0,1]$ and zero on $[2,\infty)$. Set $m=\int u$ and $v=\int u^2$. Direct integration gives

$$
a/2\le v\le a,\qquad a\log(1+T)\le m\le a\log(1+2T),\qquad
\int tu(t)^2\,dt\le a^2\log(1+2T).
$$

In particular $\sigma(\log d)/(1024d)\le m^2/v\le\sigma(\log d)/(32d)$, using $\log(2d)\le2\log d$ for $d\ge2$. For independent variables with density $u^2/v$, the expected sum of at most $d$ variables is $\le2da\log(2d)=\sigma/64$. By Markov's inequality the sum is $\le\sigma/4$ with probability at least $15/16$. Each coordinate in the support is at most $2aT\le\sigma/4$.

To impose the budget on **each tensor**, take a finite smooth nonnegative partition of unity on $[0,2aT]$ subordinate to intervals of length $\le\sigma/(4d)$ (normalize overlapping interval bumps by their sum on a neighborhood of this segment). Split each $u$ by this partition. In the expansion of $\prod_j u(t_j)$ retain just the products whose support right endpoints sum to at most $\sigma$, and call their sum $F_d$. It is bounded between zero and the full product and equals that product on $\sum t_j\le\sigma/2$, because a term nonzero there has sum of endpoints $\le\sum t_j+\sigma/4$. Thus $15v^d/16\le V_\varnothing(F_d)\le v^d$. For the one-coordinate marginal restrict the other variables to sum $\le\sigma/4$. The entire $r$ interval then fits in the region of equality, giving $V_{\{r\}}(F_d)\ge(15/16)m^2v^{d-1}$. For two coordinates the unrestricted product gives $V_{\{r,s\}}(F_d)\le m^4v^{d-2}$. These inequalities prove (4), including bounded $d$.

Now use $F(t)=\prod_{i=1}^I F_{J_i}((t_h/\theta_i)_{h\in H_i})$. Expansion gives budget $\le\sigma\sum_i\theta_i\le\sigma$. If $T\subset H_i$, change variables in each block. The factors from other blocks cancel, and

$$
\frac{V_T(F)}{V_\varnothing(F)}
=\theta_i^{|T|}\frac{V_T(F_{J_i})}{V_\varnothing(F_{J_i})}. \tag{5}
$$

Indeed the denominator gains $\theta_i^{J_i}$ and the numerator $\theta_i^{J_i+|T|}$ in block $i$. Write $\nu_N(n)=w(n)/Z$. Dividing §3.2, steps 2 and 3, by step 1, using (4)–(5) and $\theta_i\log J_i=\log 2$, gives numerical $c_0,C_0>0$ such that, for $r,s\in H_i$, $r\ne s$,

$$
\nu_N(n+r\in\mathbb P)\ge c_0/J_i,\qquad
\nu_N(n+r,n+s\in\mathbb P)\le C_0/J_i^2. \tag{6}
$$

For each fixed stage take $N$ large enough that the errors in the ratios are smaller than half the lower scale in the first bound and the upper scale in the second. This is possible simultaneously for all the finitely many coordinates and all admissible classes. The threshold for (6) can depend on the shifts, group sizes, functions and their finite decompositions. The constants in (6) apply at every stage.

### 3.4. Congruences and the number of rows

For $2\mid W$ choose $b\equiv0\bmod 2$. For every odd $p\mid W$ choose $-b$ to be a nonsquare modulo $p$. CRT gives an admissible $b(N)$ since every shift is an odd square. Formula (3) now gives, on the support of **this same** $\nu_N$,

$$
-n\bmod p\notin Q_p\quad(p\le z). \tag{7}
$$

To convert mass to counts, $W\le z^z\le\log N$ eventually, $\mathcal B\le\log N$, and §3.2 gives $Z\gg_F N/(\log N)^{k+1}$. In the expanded divisor sum inside (3) each coefficient has absolute value at most $\sum_\alpha\prod_h\|g_{\alpha h}\|_\infty$. With $\tau$ the divisor function this gives $w(n)^2\ll_F\prod_h\tau(n+h)^4$.

For integer $m_0\ge1$, $\tau(v_0)^{m_0}\le d_{2^{m_0}}(v_0)$, where $d_\ell$ counts ordered $\ell$-factor factorizations. Indeed, for each $p^e\parallel v_0$, distribute its $e$ levels among $2^{m_0}$ factors according to which of the $m_0$ chosen divisors contain each level. From the resulting exponents one recovers the chosen divisors. Summing first over the last factor gives $\sum_{v_0\le Y}d_\ell(v_0)\le Y(1+\log Y)^{\ell-1}$. With $N>\max H$, Hölder on $k$ coordinates therefore gives

$$
\sum_n w(n)^2\ll_F
\prod_{h\in H}\left(\sum_{v_0\le3N}\tau(v_0)^{4k}\right)^{1/k}
\ll_{F,k} N(1+\log(3N))^{2^{4k}-1}.
$$

Divide by $Z^2$ and absorb the fixed constant in one logarithm. For $D=2^{4k}+2k+2$ and sufficiently large $N$ we obtain

$$
\sum_n\nu_N(n)^2\le \frac{(\log N)^D}{N},\qquad
|E\cap\operatorname{supp}\nu_N|\ge \frac{\nu_N(E)^2N}{(\log N)^D}. \tag{8}
$$

The second inequality is Cauchy–Schwarz. The exponent may grow with the stage.

## 4. Reserving a block of rows for each recurrent pattern

For fixed $H$ the exact pattern of $n$ is $P_H(n)=\{h\in H:n+h\in\mathbb P\}$. Pass to an increasing subsequence of integers $N$ along which its distribution under $\nu_N$ converges, coordinatewise on the finite set $2^H$. Denote the limit by $\lambda_I$. Use the class selected in §3.4 throughout.

**Row lemma.** Fix a nonempty $P\subseteq H$ with $\lambda_I(\{P\})>0$ and a finite $R$ satisfying (2). At arbitrarily large scales on this subsequence there is a block $U\subset[N,2N]$ of rows of exact pattern $P$ such that $U\times P$ consists of distinct prime entries, $R\cup U$ satisfies (2), and

$$
|U|\ge \frac{3N}{(\log(3N))^{\omega(3N)}}. \tag{9}
$$

We can require $N>\max H$ and $N>r+h$ for every $r\in R$, $h\in H$.

**Proof.** Fix $s\in P$. Let $\mathcal D$ consist of the primes dividing some $r+s$ with $r\in R$. Fix $\eta=\lambda_I(\{P\})/2$. Eventually the exact pattern has mass at least $\eta$, $z$ exceeds every member of $\mathcal D$, and $N>4|R|$ and all the stated height bounds. By (7)–(8) at least $\eta^2 N/(\log N)^D$ rows on the support have this pattern. Put $q=\max(8,1+\max H)$, so the shifts are distinct modulo $q$. Retain the most numerous residue class of rows modulo $q$ as $U$. Then

$$
\frac{\eta^2}{q}\frac{N}{(\log N)^D}\le |U|\le N/q+1\le N/4
$$

eventually. An equality $n+h=n'+h'$ in $U\times P$ first forces $h=h'$ modulo $q$, hence $h=h'$ as integers, then $n=n'$. Each entry is prime by the pattern. Since $D,q,\eta$ are fixed before increasing $N$, eventually $\omega(3N)\ge D+1$ and (9) follows.

For $p\in\mathcal D$ keep the witness $q_p$ of (2) for $R$. Equation (7) makes it safe for every new row. For $p\le N$ outside $\mathcal D$ use $s\bmod p$ as witness. It belongs to $Q_p$, no $r+s$ is divisible by $p$, and each $n+s$ is a prime greater than $N$. Finally if $p>N$, then $|R\cup U|\le N/2<(p+1)/2=|Q_p|$. Some square avoids the negatives of all rows. This proves (2) for the enlarged set. $\square$

## 5. From finite patterns to infinite sets

Fix $\omega,g$. For each $i$ choose $T_i$ so that $g(x)\ge i$ whenever $x\ge T_i$. Start with $R=H=\varnothing$. At stage $I$ apply the column lemma $J_I$ times, updating $H$ after each addition. Put every new column above all earlier columns, above $T_I$, and above every earlier recorded $3N$. This gives $H_I$. Take a limit $\lambda_I$ as in §4 for the enlarged $H$. In any order, apply the row lemma to **every** nonempty exact pattern of positive $\lambda_I$-mass. For each record $(N_{I,P},U_{I,P})$, choose $N_{I,P}$ above all previous right endpoints and add $U_{I,P}$ to $R$ immediately. Each stage is finite, (2) persists, and every later column is protected on all already reserved rows. The finite table includes entries which will be discarded.

For $i\le I$ put $Z_i=|P_H(n)\cap H_i|$. By (6), $\mathbb E Z_i\ge c_0$ and $\mathbb E Z_i^2\le\mathbb E Z_i+C_0$, summing the ordered off-diagonal pairs in the second moment. Cauchy–Schwarz gives

$$
\Pr(Z_i>0)\ge\frac{(\mathbb E Z_i)^2}{\mathbb E Z_i+C_0}
\ge \frac{c_0^2}{c_0+C_0}=:\delta_*>0. \tag{10}
$$

This holds under the limit law $\lambda_I$ as well, with the same $\delta_*$ for every $i,I$.

Label all the candidate columns by the countable set $\Sigma=\bigcup_i\{i\}\times\{1,\ldots,J_i\}$. Identify patterns with their indicator vectors and extend $\lambda_I$ by zeros after stage $I$. The product $\{0,1\}^{\Sigma}$ is compact metrizable, hence its probability measures are weakly sequentially compact. Take a limit $\lambda$ along $I_\ell\to\infty$. Every cylinder involving finitely many coordinates is open and closed, so its probabilities converge. This is the second limit, taken after the fixed-stage limits defining $\lambda_I$.

Let $E_i$ mean that at least one coordinate of group $i$ is one. By (10) $\lambda(E_i)\ge\delta_*$. Consequently $\lambda(\bigcup_{i\ge m}E_i)\ge\delta_*$ for every $m$, and continuity from above gives $\lambda(\limsup_i E_i)\ge\delta_*$. Remove all zero-mass finite cylinders, a countable union of null sets. Choose a remaining $y\in\limsup_i E_i$. It hits infinitely many groups and every finite cylinder containing it has positive mass.

Put $m_0=0$. Given $m_{j-1}$, select a coordinate $b_j$ at which $y=1$ from a group **after** $m_{j-1}$, identifying the label with its column value. Put $B_j=\{b_1,\ldots,b_j\}$. The cylinder requiring ones on $B_j$ contains $y$. Its positive mass persists at some stage $m_j=I_\ell$ at or beyond the group of $b_j$. Thus a nonempty exact pattern $P_j\supseteq B_j$ has positive $\lambda_{m_j}$-mass. Take its reserved block $(N_j,U_j)=(N_{m_j,P_j},U_{m_j,P_j})$. In particular the next selected column is constructed after all rows of $U_j$ have entered $R$.

## 6. Coprimality and the count

Set $A=\bigcup_j U_j$, $B=\{b_j:j\ge1\}$. Both sets are infinite by the strict stage order, disjoint intervals and positivity of the block sizes. Inductively add first the new column $b_j$ on all previously selected rows. They were candidates when $b_j$ was made, so the column lemma makes these entries coprime to one another and to every previously selected entry. Next add $U_j$ on $B_j$. These entries are distinct primes, all greater than $N_j$. Every entry on an older selected row, including its entry in the column just added, is less than $N_j$ by the height condition in the row lemma. It is therefore coprime to each new prime. This proves the assertion for all pairs of positions, since any two occur together at a finite step.

Take $x_j=3N_j$. All sums in $U_j+B_j$ are $\le x_j$ and distinct. In particular $U_j+b_1$ supplies $|U_j|$ distinct primes and (9) gives (1). The scales strictly increase to infinity. If $b_j$ belongs to group $i_j$, then $i_j\ge j$ and $b_j>T_{i_j}$. For $b_j\le x<b_{j+1}$ this gives $|B\cap[1,x]|=j\le g(x)$. Finally $b_j<N_j$ and $b_{j+1}>3N_j$, so exactly $j$ columns are counted at $x_j$. This proves Theorem 1. In each fixed column $b_i$, every entry from $U_j$ with $j\ge i$ is prime, so only finitely many entries there can be composite. $\square$

## 7. Finite verification and AI disclosure

The accompanying Python script uses trial division and integer greatest common divisors. Its main example reserves two candidate columns and two observed patterns at each of three stages. It checks the exceptional-prime conditions in the row lemma by Euler's criterion, and tests (2) at all primes up to $2|R|$ (also at 2). At larger odd primes (2) follows from $|Q_p|>|R|$. The adopted sets are

$$
A_{\rm fin}=\{66,2476,2748,112302,131580,149532\},\qquad
B_{\rm fin}=\{1,361,1681\}.
$$

All $18$ sums are distinct. The $153$ pairs comprise $18$ on a common row, $45$ in a common column and $90$ sharing neither. Every gcd is one. The two composite entries are $427=7\cdot61$ and $4429=43\cdot103$. Direct counting gives

| $x$ | $180$ | $5904$ | $314496$ |
|---|---:|---:|---:|
| $S_{A_{\rm fin},B_{\rm fin}}(x)$ | 1 | 9 | 18 |

The script checks all 22 nonempty selections permitted by its recorded table. A second example uses the actual first two group sizes $4,16$ and checks all 15 pairs of six sums. These computations check the finite congruences, ordering and grid entries. The limiting pattern masses and the asymptotic row counts are established in §§3–5. To reproduce from this directory, run the following with Python 3 and assertions enabled. [Verification script](./verify.py)

~~~sh
python3 -B verify.py
~~~

OpenAI's Codex developed the proof and prepared this revision. All checking so far was also done by AI: separate Codex sessions refereed the preceding draft and §3 of this revision, and Anthropic's Claude independently checked the whole preceding draft and §3 of this revision, and read everything except §§3.1–3.3. The finite verification script was rerun at each check. The manuscript has not undergone human peer review or formal proof verification. Corrections are welcome.
