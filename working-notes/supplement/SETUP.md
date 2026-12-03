# Erdős #432 で数えるもの


## 原問題と構成で使う条件

無限集合 $A,B\subseteq\mathbb N$ を一組固定し、$E=A+B$、$S(x)=|E\cap[1,x]|$ と置く。Straus の問いは、次の条件の下で $S(x)$ がどれだけ速く増え得るかである。

$$
\forall s,t\in E,\qquad s\ne t\ \Longrightarrow\ \gcd(s,t)=1. \tag{V}
$$

同じ値の二つの表示は (V) に抵触しない。例えば $\{2,10\}+\{1,9\}=\{3,11,19\}$ では $2+9=10+1=11$ と二度現れる。Erdős–Graham の p. 85 でも、条件が掛かっているのは和集合の元である。[Erdős–Graham, *Old and New Problems and Results in Combinatorial Number Theory*, p. 85](https://mathweb.ucsd.edu/~ronspubs/80_11_number_theory.pdf#page=85)

指定原稿が構成するのは、さらに

$$
\forall (a,b),(a',b')\in A\times B,\qquad
(a,b)\ne(a',b')\ \Longrightarrow\ \gcd(a+b,a'+b')=1 \tag{G}
$$

を満たす格子である。各和は 2 以上なので、(G) なら加法写像は単射で (V) も従う。(G) での構成は原問題の下界に使える。全組についての上界を主張する際は (V) を仮定して証明する必要がある。固定した $x$ ごとに最適な有限格子を取り直す問題とも区別する。

## 到達点と残る差

1. **上界。** (V) を満たす任意の組と任意の $x$ に対し $S(x)\le\pi(x)$。各 $s\le x$ にその最小素因数を対応させると単射になる。素数定理から $S(x)=o(x)$ は既に従う。同じ単射を合成数だけに使うと、$x$ 以下の合成数の和の値は高々 $\pi(\sqrt x)$ 個。和集合であることを利用した次の尺度は、例えば各固定組について $S(x)=o(\pi(x))$ か、さらに固定対数冪の節約があるかである。[Lee, 上界の定理と証明](https://raw.githubusercontent.com/lsngchl/Erdos432/main/2026-06-23_Erdos432.tex) · [Soprunov, Theorem 2.1 の $q=1$](https://academic.csuohio.edu/soprunov-ivan/wp-content/uploads/sites/93/2023/02/primes.pdf)
2. **部分列。** 指定原稿の定理 1 の順序は「任意の実関数 $\omega,g\to\infty$ に対し、ある無限 $A,B$ とある狭義増加列 $x_j\to\infty$ が存在し、(G) が全格子で成立し、すべての $j$ で $S(x_j)\ge x_j/(\log x_j)^{\omega(x_j)}$」。$B$ は奇数平方だけからなり、$B(x)=|B\cap[1,x]|\le g(x)$ が全十分大 $x$ で成立し、$B(x_j)=j$。下界は第一列だけで足りる。例えば $\omega=\log\log x$ を十分大きい $x$ で指定すると、一組で $\limsup\log S(x)/\log x=1$。これは全組に対する固定の冪節約 $S(x)\ll_{A,B}x^{1-\epsilon}$（$\epsilon>0$）を排除する。指定原稿の定理 1・系・§6
3. **全スケール。** Davis の研究ノートの定理は、$F:\mathbb N\to[1,\infty)$、$\log F(x)/\log x\to0$ を先に与えると、$1\in B$ で (G) を満たす無限の一組が存在し、全十分大な整数 $x$ で第一列が少なくとも $F(x)$ 個の和を与えるというもの。$F$ ごとに組を選べる。これと上の部分列定理のいずれからも、一組で全十分大 $x$ に $S(x)\ge x^c$（ある固定 $c>0$）は出ない。[Davis, 単一格子の定理](https://github.com/1337isnot1337/solved-conjectures/blob/main/docs/research-results/straus-coprime-sumset/README.md)
4. **片側と和の区別。** (V) の固定組では任意の固定 $k\ge1$ について $A(x),B(x)\ll_{A,B,k}x/(\log x)^k$。反対側の $k$ 個を固定して、合成数を含む例外と固定シフトの素数組を別々に数える。$S(x)\le A(x)B(x)$ なので、この片側評価だけから和の同じ上界は出ない。[Davis, *Fixed-width coprime grids and prime difference patterns*, 末段](https://github.com/1337isnot1337/solved-conjectures/blob/main/docs/research-results/straus-coprime-sumset/prime-patterns.md)

## 障害を式にする

上界側では、各素数 $p$ で $E\cap p\mathbb Z$ の**値**が高々一つという制約を、整数の高さ $x$ における $\log S(x)$ の損失に変換したい。有限長方形の独立一様な行・列は剰余の畳み込みを与えるが、$a+b\le x$ で切ると独立性が失われ得る。(V) の下では表示の重複もある。

下界側では、指定原稿の篩が各組にヒットする確率を下から抑え、二段の部分列抽出で無限に両立する列を選ぶ。その列に対応する行ブロックを遠方に置いても (G) は守れるが、次の良い尺度までの距離は評価していない。個々の尺度のパターン分布から、同じ列をすべての尺度で使うのに十分な情報が残るかが問題となる。指定原稿 §§3.4–6
