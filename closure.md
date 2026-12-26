# Reversal of one effective interaction

We use finite zero-field networks with distinct marked vertices $u,v$, and positive finite edge conductances $g_e=\sinh^2 K_e$. Delete zero edges. Independent fair signs $\epsilon_e$ multiply the nonnegative magnitudes $K_e$ in the Gibbs weight
$$
       \exp\left(\sum_{e=ij}\epsilon_e K_e\sigma_i\sigma_j\right).
$$
Write $C$ for the effective conductance with edge weights $g_e$, $X=\langle\sigma_u\sigma_v\rangle$ for the thermal correlation at fixed signs, $Z=\operatorname{atanh}X$, and $Q=\mathbb E X^2$ averaging the signs. The two-terminal weight after summing out all other spins is proportional to $\exp(Z\sigma_u\sigma_v)$ by global reversal. The law of $Z$ is symmetric by a gauge flip at $u$.

For an arbitrary fixed external interaction $b$ put
$$
 \begin{split}
 I(b)&=\mathbb E\left(\frac{\tanh(b+Z)-\tanh(b-Z)}{2}\right)^2,\\
 S(b)&=\mathbb E\operatorname{sech}^2(b+Z).
 \end{split}
$$
Consider the inequality
$$
                          I(b)\le C S(b)\quad(b\in\mathbb R).       \tag{1}
$$
At $b=0$ it is precisely $Q/(1-Q)\le C$. We use the comparison method of [Pei, §11.5](https://peabrane.github.io/files/pei-2026-dancing-with-frustration.pdf#page=148), including the scalar series inequality (11.8). Our test uses just the reversal of the **entire** effective interaction. This allows new networks as inputs to series and parallel composition. We give all details.

## 1. Composition

Write $\phi_a(x)=(a+x)/(1+ax)$ and let $a=\tanh b$. For any $x\in(-1,1)$, the squared half-difference of $\phi_a(\pm x)$ and the mean of $1-\phi_a(\pm x)^2$ are
$$
  \frac{(1-a^2)^2x^2}{(1-a^2x^2)^2},\qquad
  \frac{(1-a^2)(1-x^2)(1+a^2x^2)}{(1-a^2x^2)^2}.                 \tag{2}
$$
Their ratio is at most $x^2/(1-x^2)$. This proves (1) for a single edge.

Use two independent networks with conductances $C_1,C_2$ meeting only at the identified terminals. In parallel $Z=Z_1+Z_2$. Give the summands independent additional fair signs, which preserves their joint law. For any function $F$ of two signs, the mean squared half-difference under simultaneous reversal is at most the sum of those under individual reversals. Expand in $1,\epsilon_1,\epsilon_2,\epsilon_1\epsilon_2$ and use orthogonality. Apply this to $\tanh(b+\epsilon_1 Z_1+\epsilon_2 Z_2)$ conditional on $Z_1,Z_2$. After averaging, each single reversal is bounded by $C_i S(b)$ using (1) in that network with the other interaction absorbed into $b$. This proves (1) with conductance $C_1+C_2$.

In series $X=X_1X_2$ by summing the spin at the joining vertex. For fixed $z=X_2$,
$$
          \phi_a(xz)=\text{constant in }x+
                      \lambda_a(z)\phi_{az}(x),\qquad
          \lambda_a(z)=\frac{z(1-a^2)}{1-a^2z^2}.
$$
Reversing $X_1$ alone reverses $X$. By (1) in the first network,
$$
          I(b)/C_1\le\mathbb E\big[\lambda_a(X_2)^2
                                      (1-\phi_{aX_2}(X_1)^2)\big].
$$
Use the other reversal for $I(b)/C_2$. At $X_1=x,X_2=z$ the sum of the two integrands is bounded by $1-\phi_a(xz)^2$. Indeed divide by this last expression, then use
$$
          \frac{z^2(1-a^2)}{1-a^2z^2}\le z^2,\qquad
          z^2(1-x^2)+x^2(1-z^2)\le1-x^2z^2.
$$
This gives (1) for the series conductance. If either conductance vanishes, the series claim follows directly from independence of spins in distinct connected components.

## 2. A small-cut estimate

Suppose that for a vertex bipartition separating $u$ and $v$, the cut consisting of all edges between the two parts has total conductance at most $s<1$. Then
$$
 Q\le \frac{s}{1+s},\qquad
        \left(1-2s-\frac{s}{1-s}\right)\mathbb E\sinh^2 Z\le Q.    \tag{3}
$$
The first estimate is [Pei, Theorem 11.8](https://peabrane.github.io/files/pei-2026-dancing-with-frustration.pdf#page=144). The second controls rare large interactions by the same cut.

Condition on all signs off this cut. Reversing all cut signs reverses $Z$ by flipping all spins on one side. Denote by $D_e$ the half-difference between the values at the two signs of edge $e$. We have $|D_e Z|\le K_e$. Indeed $2Z$ is the logarithm of the ratio of partition sums with $\sigma_u\sigma_v$ fixed at $+1$ and $-1$ respectively. Flipping one sign varies each logarithm by at most $2K_e$.

In this paragraph use conditional expectations. For each cut edge write the two values of $Z$ as $b\pm k$, $|k|\le K_e$, holding the remaining signs fixed. Let $\mathbb E_e$ average those two possibilities. By (2) and the hyperbolic addition formulas,
$$
 \begin{split}
   (D_e\tanh Z)^2 &\le g_e\,\mathbb E_e\operatorname{sech}^2 Z,\\
   (D_e\sinh Z)^2 &\le g_e\,\mathbb E_e\cosh^2 Z,\\
   (D_e\cosh Z)^2 &\le g_e\,\mathbb E_e\sinh^2 Z .
 \end{split}
$$
For functions of independent fair signs the sum of the expected squared differences counts each squared nonconstant Walsh coefficient with multiplicity equal to its degree. It thus dominates the variance, and twice the variance for an even function. Since $\tanh Z,\sinh Z$ are odd and $\cosh Z$ is even, the first inequality proves the conditional cut bound. With $W=\mathbb E\sinh^2 Z$ the next two give
$$
                 W\le s(1+W),\qquad
                 \operatorname{Var}(\cosh Z)\le s W/2 .
$$
Now $0\le\mathbb E\cosh Z-1\le W/2$, and
$$
 \begin{split}
 W-\mathbb E\tanh^2 Z
   &=\mathbb E[(\cosh Z-1)^2(1+\operatorname{sech} Z)^2]\\
   &\le 4\mathbb E(\cosh Z-1)^2\le2sW+W^2 .
 \end{split}
$$
Inserting $W\le s/(1-s)$ in the last factor and averaging the off-cut signs proves (3).

Consequently, if $s\le1/10$ and
$$
                             Q\le \tfrac35 C,                    \tag{4}
$$
then (1) holds. Indeed (2) gives $S(b)\ge(1-a^2)(1-Q)$ and $I(b)\le(1-a^2)\mathbb E\sinh^2 Z$, since $(1-a^2 x^2)^2\ge(1-a^2)(1-x^2)$. By (3) and (4),
$$
              \frac{I(b)}{S(b)}
                 \le \frac{11}{10}\frac{45}{31}\frac35 C
                 =\frac{297}{310} C .
$$
This also proves a strict improvement for uncomposed networks satisfying these hypotheses whenever $C>0$.
