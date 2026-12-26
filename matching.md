# Arbitrarily strong matching edges, simultaneously for all terminal pairs

Here is an application where there is **no separation requirement** on the terminals.

**Theorem.** On a finite simple triangle-free graph of maximum degree at most four, let $M$ be any matching. Give its edges arbitrary finite magnitudes. If
$$
             g_e=\sinh^2 K_e\le 1/1000\qquad (e\notin M),          \tag{13}
$$
then $Q/(1-Q)\le C$ for **every** pair of distinct vertices. The same choice of magnitudes is allowed for all the tests. In particular $M$ may be a perfect matching of a square box.

Use [the model and reversal test](closure.md). Form blocks by pairing the endpoints of every matching edge with $g_e\ge1/50$, leaving all other vertices as singleton blocks. We call such pairs strong. A strong block has outgoing sum at most $6/1000$, and every block has outgoing sum at most $1/40$ since an unpaired vertex has at most one edge of conductance above $1/1000$. Each block uses only singleton pieces and at most one connector.

## 1. Reductions

If $u,v$ are in the same block, remove their direct edge. In the new partition they are unpaired, with no remaining link to one another. The [block estimate (8)](blocks.md) followed by [parallel composition](closure.md) proves the claim. The same argument applies when both vertices are unpaired from the outset. If the two blocks $A,B$ are distinct and nonadjacent, (8) applies directly.

Suppose now that at least one of $A,B$ is strong and there is a link between them. The links between these two blocks form a matching, since two sharing a vertex would create a triangle. Thus there are one or two of them, each with conductance at most $1/1000$. Delete them all to give the background graph. Denote by $C_0$ its conductance between $u,v$, and by $C_{ij}$ that between any $i\in A,j\in B$, all in this same background. The cut at the strong block gives $C_{ij}\le 6/1000$. In particular
$$
            C_0\le 6/1000,\qquad C_{ij}\le5 C_0 .
$$
For the latter bound, use a minimizing potential with $u,v$ at one and zero. Its absolute drop from $u$ to $i$ and from $v$ to $j$ is at most $\sqrt{50 C_0}$ each, and that from $i$ to $j$ at most $\sqrt{C_0/C_{ij}}$ if $C_{ij}>0$. Thus $C_{ij}/C_0\le(1+2\sqrt{50 C_{ij}})^2<5$ when connected. The disconnected case is immediate.

Let $m_{ij}$ denote the corresponding background spin correlation. We have
$$
                     \mathbb E m_{ij}^2\le C_{ij}/15 .           \tag{14}
$$
Indeed in [the charge bound (10)](blocks.md) the piece terms vanish and one can replace $3l/2$ by $l$ because $a_1=0$. Repeating §4 there with $s=1/40$, $q=s e^s<1/38$ and $e^{2s}<20/19$, the link and connector coefficients are bounded by $e^{2s}2q/(1-q)^3$ and $s e^{2s}q/(1-q)^2$ respectively, both below $1/15$.

## 2. Restoring one or two links

Label the deleted links by $i=1,2$ and let $g_i$ be their conductances, $p_i=g_i/(1+g_i)$. For a missing second link use $g_2=p_2=0$ and ignore its sign. At fixed background signs write $\langle\cdot\rangle_0$ for the Gibbs mean, $U=\sigma_u\sigma_v$, and $L_i$ for the spin product on link $i$. Use the notation
$$
 \begin{split}
 x=\langle U\rangle_0,\quad
 x'=\langle U L_1 L_2\rangle_0,\quad y_i=\langle L_i\rangle_0,\quad
 z_i=\langle U L_i\rangle_0,\quad z=\langle L_1 L_2\rangle_0 .
 \end{split}
$$
If the second link is missing take $L_2=1$. When both are present $x'$ is the correlation of the other two vertices, one in each strong block. Hence (14) controls $x$ and each $y_i$ of a present link. It also controls $x'$ when both links are present.

Let $\alpha_i=\epsilon_i\sqrt{p_i}$ for the independent signs of the links. The restored correlation is exactly
$$
      \frac{X+R}{D+B_0},\quad
      X=x+\alpha_1\alpha_2 x',\quad R=\alpha_1 z_1+\alpha_2 z_2,\quad
      D=1+\alpha_1\alpha_2 z,\quad B_0=\alpha_1 y_1+\alpha_2 y_2
$$
by expanding the factors $1+\alpha_i L_i$. Here $D\in[0.999,1.001]$ and $|R|,|B_0|\le0.064$. Average the square over simultaneous sign reversal of the two links. This gives
$$
 \frac{(X^2+R^2)(D^2+B_0^2)-4X R D B_0}{(D^2-B_0^2)^2}
             \le R^2/D^2+2X^2+B_0^2 .
$$
Indeed the $X^2$ coefficient is at most $1.1$, the mixed term at most $0.3|X B_0|$ in magnitude, and the $R^2$ term exceeds $R^2/D^2$ by at most $3R^2 B_0^2/(D^2-B_0^2)^2\le0.02 B_0^2$. Averaging over all signs, (14) bounds the last two terms on the right by
$$
          \mathbb E(2X^2+B_0^2)
             \le (2+10p_1p_2+5(p_1+p_2))C_0/15<C_0/5             \tag{15}
$$
for $C_0>0$, with zero if $C_0=0$.

## 3. The loss from the endpoint displacements

For each present link $i$, record a displacement in $A$ if its endpoint is different from $u$, and likewise in $B$ relative to $v$. Let $r_i$ be the sum of the resistances $1/y$ of the strong edges across which such displacements occur, where $y$ denotes the conductance of a strong edge. Put $r_i=0$ if the link is missing.

By flipping spins and signs we may gauge the strong edges positive for the following pointwise estimates. Absolute correlations and the product $z z_1 z_2$ are unchanged. At either endpoint of a strong edge the sum of all other magnitudes is at most $3/\sqrt{1000}<0.095$. If a spin product contains one endpoint and omits the other, conditioning on every spin except that endpoint bounds the magnitude of the mean by $\tanh(K+0.095)$, where $\sinh^2 K=y$. Thus for every displacement of link $i$,
$$
            1-z_i^2\ge e^{-0.19}/(1+y)\ge \frac{0.8}{51y}.
$$
Here $y\ge1/50$. There are at most two displacements, so $1-z_i^2\ge r_i/128$.

Write $P=p_1p_2$, $G=g_1+g_2$, and $V=\sum_i p_i(1-z_i^2)$. Averaging over the link signs at fixed background,
$$
 \mathbb E_{\rm links}[R^2/D^2]
    =\frac{(p_1z_1^2+p_2z_2^2)(1+Pz^2)-4P z z_1 z_2}
            {(1-Pz^2)^2}
       \le \frac{G}{1+G}-\tfrac9{10}V.                           \tag{16}
$$
To verify this note $G/(1+G)=(p_1+p_2-2P)/(1-P)$, and the first term on the right of the equality is at most $p_1+p_2-V+0.01P$, using $P\le10^{-6}$ and $p_1+p_2\le0.002$. For $P=0$ the comparison is immediate. Otherwise both blocks are strong.

* If both strong conductances are at least ten, each strong-edge spin product has mean at least $\tanh(\operatorname{arsinh}\sqrt{10}-0.095)>0.94$, by the same single-site conditioning. Their product has mean at least $0.88$ by a union bound on disagreements. Here $z$ is this latter mean. Either $z_1,z_2$ are the two single-edge means or they are $1,z$ in some order. Hence $z z_1 z_2>0.7$ and the remaining term is at most $-2.8P$.
* Otherwise a strong edge of conductance below ten has a displacement for one of the links. Thus $V\ge (0.8/11)\min(p_1,p_2)\ge70P$, whereas the remaining term is at most $4.01P$.

These verify (16). Since $p_i\ge g_i/1.001$, the loss $\tfrac9{10}V$ is at least $\sum_i g_i r_i/160$. Together with (15) this yields
$$
                Q\le \frac{G}{1+G}+\frac{C_0}5-\sum_i g_i r_i/160 .
                                                                    \tag{17}
$$

## 4. Electrical comparison

At any admissible potential with terminal values one and zero, reserve half of the background energy, giving at least $C_0/2$. For a link $i$ its energy is at least $g_i$ minus $2g_i$ times the sum of absolute potential displacements across the indicated strong edges, by the tangent bound for a square at one. Use the other half of the background energy on those strong edges. For a displacement $h$ on a strong edge of conductance $y$ we have $yh^2/2-2g_i|h|\ge-2g_i^2/y$. Each strong edge is used at most once since the links form a matching. Thus
$$
                    C\ge G+C_0/2-2\sum_i g_i^2 r_i .
$$
The function $c\mapsto c/(1+c)$ is one-Lipschitz on $[0,\infty)$ and its derivative is at least $0.96$ on $[0,G+C_0/2]\subset[0,0.005]$. Consequently
$$
                 \frac C{1+C}\ge\frac{G}{1+G}+0.48 C_0
                                      -2\sum_i g_i^2 r_i\ge Q
$$
by (17) and $g_i\le1/1000$. This completes the proof.
