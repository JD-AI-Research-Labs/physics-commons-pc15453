# Summing over the edges between blocks

Use the model and notation from [the reversal argument](closure.md). Here a block is any member of a partition of the vertex set. It need not be a graph-theoretic block. Edges between distinct blocks are called links. The blocks and links form a quotient multigraph.

## 1. Hypotheses and result

The terminals must be in **different, nonadjacent blocks** $A,B$. The sum $s_H$ of the conductances of links incident to any block $H$ satisfies
$$
                              s_H\le s=1/10.                      \tag{5}
$$
Inside each block we allow the following structure.

* Take a tree whose vertices are replaced by arbitrary connected graphs $H_j$, including singletons. The graph at each vertex will be called a piece.
* Join neighboring pieces by a two-terminal network, called a connector, between a vertex of one and a vertex of the other. The interiors of the connectors are mutually disjoint and meet no piece. All links and the marked terminals $u,v$ attach at vertices of the pieces.
* Each connector of electrical resistance $R$ satisfies the ordinary resistance bound
$$
                \mathbb E\langle \sigma_i\sigma_j\rangle^2
                         \le 1/(1+R)                              \tag{6}
$$
between its own terminals in isolation. For example take a single edge, any two-terminal series-parallel network by [§1](closure.md), or a previously established instance of the present result. Use positive finite resistances.
* At each piece take the maximum effective resistance within it between attachment vertices, including $u,v$ if present. Count endpoints of links and connectors as attachment vertices. With fewer than two such vertices use zero. Write $D_H$ for the largest sum of these maxima along any simple path in the tree of the block, counting both ends and allowing a one-vertex path. Require
$$
                             D_H\,s_H\le 3/10.                     \tag{7}
$$
The resistances of the connectors do not enter $D_H$.

Then
$$
               \boxed{Q\le\tfrac35 C,\qquad
                  I(b)\le\tfrac{297}{310}C S(b)\quad(b\in\mathbb R).} \tag{8}
$$
Only the first inequality needs proof, by [the cut estimate](closure.md) on the links leaving $A$. The second is useful for further composition. In particular any trees inside the blocks, with arbitrary positive magnitudes, work by using singleton pieces.

## 2. Integrating a whole block

The argument starts from [Kuang's single-vertex expansion, §1](https://github.com/fykuang02/open-problem/blob/af0fb0a4d692b6ce4d12f7421a33941a0a2ffe23/problems/PC-15453/README.md). Here one step retains the internal correlations of a block. For a vertex set $U$ write $\sigma_U=\prod_{i\in U}\sigma_i$. Starting from $U=\{u,v\}$ choose a block $H$ meeting $U$ by a fixed rule. Sum out all of $H$, including connector interiors. Let $\mu_H$ and $\mu_0$ be the Gibbs laws on $H$ and on its remaining complement when all the current links at $H$ are omitted. The denominator for restoring these links is
$$
                (\mu_H\otimes\mu_0)
                    \left[\exp\left(\sum_{e=ij}\epsilon_e K_e
                                                    \sigma_i\sigma_j\right)\right]
                      \ge1
$$
by Jensen and zero mean of every spin. The numerator has the additional factor $\sigma_U$. Bound the squared correlation by the squared numerator and expand each link factor as $\cosh K_e+\epsilon_e\sigma_i\sigma_j\sinh K_e$. On averaging over the independent link signs, only equal chosen subsets survive.

For each chosen subset $L$ of the current links at $H$, toggle their endpoints in $U$, using parity at repeated endpoints. The resulting summand has the factors
$$
        \prod_{e\in L}g_e\prod_{e\text{ omitted}}(1+g_e),
         \qquad \mu_H(\sigma_{U'\cap H})^2,\qquad
                      \mu_0(\sigma_{U'\setminus H})^2 ,
$$
where $U'$ is the toggled set and the product over omitted edges uses only the other current links at $H$. Delete $H$, continuing the recursion on the complement until the source set is empty. Within any visited block the terminal factor vanishes for odd parity by spin reversal.

Write $F$ for the set of all chosen links. At each visited block $H$ let $T_H$ be the set of sites with odd total incidence of links of $F$, toggled also at any marked terminal in $H$. This is exactly the source set for the isolated block factor at deletion. A block can also be incident to $F$ yet remain undeleted if all those toggles cancel at every vertex at termination. In that case $T_H$ is empty, the factor is one and no connector is selected in §3. Thus the quotient graph on $F$ has odd vertices precisely $A,B$. Every visited block is one of these or was reached by a chosen link from a previously deleted block. Hence all visited blocks are incident to $F$, and $F$ is connected because the two odd vertices have to be in the same component. Each $F$ determines its history by the rule for the next block and the subset of $F$ among its remaining links. In particular no multiplicity factor occurs. With $l=|F|\ge2$ there are at most $l+1$ visited blocks and the omitted factors together are bounded by $e^{(l+1)s}$. All block signs remain independent for each deterministic summand.

## 3. Routing inside blocks

Remove a connector in the tree of a visited block. Select that connector if the number of sources from $T_H$ on either one of the resulting sides is odd. The two parities agree since $|T_H|$ is even. For fixed signs the block correlation factors as the product of the selected connector correlations and spin-product correlations in the individual pieces. In each piece the new source set is its share of $T_H$ toggled at the endpoints of selected connectors.

To see this, integrate every connector interior. Each contributes a constant times $1+x\sigma_i\sigma_j$, with $x$ its isolated correlation. Expand the product under independent zero-field piece laws. In the denominator only the empty subset survives since a nonempty subforest has a leaf. In the numerator the parity conditions force exactly the selected subset, by testing one side of each tree edge. The formula follows, including the case of coincident attachments. Bounding the piece correlations by one and using (6) on independent connector signs gives
$$
 Q\le\sum_F e^{(l+1)s}\left(\prod_{e\in F}g_e\right)P_F,\qquad
                      P_F=\prod_{i\text{ selected}}(1+R_i)^{-1}.   \tag{9}
$$

To compare with the electrical network, collapse each piece to one vertex **only for choosing a route**. Use $F$ and the selected connectors. By the just-proved parity conditions only the vertices of $u$ and $v$ are odd. Take a simple path between them. The path may pass through a block more than once. Its maximal runs inside blocks number at most $l+1$. Each run follows a simple path in that block's tree.

Fix any potential $f$ with $f(u)=1,f(v)=0$. Write $\Delta_e f$ for the drop along an edge and $\mathcal E$ for the energy, a sum of $g_e(\Delta_e f)^2$. Denote by $\mathcal E_H$ the energy in the pieces of $H$ and by $\mathcal E'_H$ that in its connectors. Within a two-terminal network of resistance $R$, the absolute terminal drop is at most $\sqrt{R\mathcal E}$ by the Dirichlet principle. Let $a_0,a_1,a_2$ be the sums along the path of absolute drops on links, across pieces and across connectors respectively. Then by Cauchy–Schwarz,
$$
 \begin{split}
  a_0^2&\le l\sum_{e\in F}(\Delta_e f)^2,\\
  a_1^2&\le(l+1)\sum_{H\in V(F)} D_H\mathcal E_H,\\
  a_2^2&\le R_*\sum_{H\in V(F)}\mathcal E'_H,\qquad
                R_*=\sum_{i\text{ selected}}R_i .
 \end{split}
$$
Here $V(F)$ denotes the blocks incident to $F$. For the middle inequality first sum the drops in each run using its total resistance bound $D_H$. Then sum over runs. No piece is used twice. Since $1\le a_0+a_1+a_2$ and $P_F\le1/(1+R_*)$, another Cauchy–Schwarz inequality gives
$$
 \begin{split}
 P_F&\le(a_0+a_1)^2+\sum_{H\in V(F)}\mathcal E'_H\\
    &\le \tfrac32 l\sum_{e\in F}(\Delta_e f)^2
                  +\sum_{H\in V(F)}
                           \big(3(l+1)D_H\mathcal E_H+\mathcal E'_H\big).
                                                                    \tag{10}
 \end{split}
$$
If no connector is selected, use $a_2=0$ directly.

## 4. Summing the charges to each edge and block

Choose one Euler trail from $A$ to $B$ for each $F$. This assignment is injective, including the identities of parallel links. The total product weight of unrestricted link walks of length $k$ from any given block is at most $s^k$ by (5), using $g_e$ for a step. Reversals of walks have the same weight.

Fix a link $e$. For each of its possible positions $j$ in a trail of length $l$, omit that step and sum over a walk of length $j-1$ from $A$ and one of length $l-j$ from $B$ read backward. The two ends must be at the two different endpoints of $e$. The two orientations give disjoint cases among these pairs of walks. So the weight with $g_e$ omitted is at most $s^{l-1}$ at that position. At least one of the first and last positions is impossible since $A,B$ are nonadjacent. Therefore
$$
                 \sum_{F\ni e,\ |F|=l}\prod_{j\in F}g_j
                                 \le(l-1)g_e s^{l-1}.             \tag{11}
$$
For a block $H$ different from $A,B$, specify an interior visit position of the trail, at most $l-1$ choices. Read the two parts out from $H$. One first step costs in total at most $s_H$ and the other steps at most $s$ each. For $A$ or $B$ just read the whole trail from that end. This gives
$$
                 \sum_{F:\ H\in V(F),\, |F|=l}\prod_{j\in F}g_j
                                \le (l-1)s_H s^{l-1}.              \tag{12}
$$

Insert (10) into (9). With $q=s e^s<1/9$ and $e^{2s}<5/4$ by the exponential series, the three types of energy terms have coefficients bounded as follows after factoring out the individual energies.
$$
 \begin{array}{ll}
 \text{link}
   &\displaystyle \tfrac32 e^{2s}\sum_{l\ge2}l(l-1)q^{l-1}
         =\tfrac32 e^{2s}\frac{2q}{(1-q)^3}<\tfrac35,\\[4pt]
 \text{piece in }H
   &\displaystyle 3D_H s_H e^{2s}\sum_{l\ge2}(l+1)(l-1)q^{l-1}
         =3D_H s_H e^{2s}\frac{q(3-q)}{(1-q)^3}<\tfrac35,\\[4pt]
 \text{connector in }H
   &\displaystyle s_H e^{2s}\sum_{l\ge2}(l-1)q^{l-1}
         =s_H e^{2s}\frac{q}{(1-q)^2}<\tfrac35.
 \end{array}
$$
We used (5), (7), (11) and (12). Thus $Q\le\tfrac35\mathcal E(f)$ for every admissible potential. Minimizing proves (8).

## 5. Distance decay with unrestricted interiors

Even if the interiors are arbitrary, with no tree or diameter condition, the expansion in §2 bounds the square of each block factor by one. Take the quotient distance $m\ge1$ between the terminal blocks. For this corollary let $s$ be any bound on the incident link sums with $q=s e^s<1$. Every Euler trail above has length at least $m$, and summing over walks from $A$ without an endpoint restriction gives
$$
                          Q\le \frac{e^s q^m}{1-q}.
$$
If the terminals are in disconnected components then $Q=0$. Thus the correlation is exponentially small in the number of blocks that have to be crossed, uniformly over their interiors, sizes and the number of links at each interface under the stated sum bound.
