# Electrical resistance and spin correlations with arbitrarily strong subgraphs

**Partial result for [Physics Commons PC-15453](https://openrsi.foundation/openrsi-physics/commons/p/PC-015453/).** On a finite square-lattice box with free boundary and zero field, give each edge a finite magnitude $K_e\ge0$ and an independent fair sign. For two distinct sites $u,v$ write $Q=\mathbb E\langle \sigma_u\sigma_v\rangle^2$ for the sign average of the squared Gibbs correlation. Give each edge electrical conductance $g_e=\sinh^2 K_e$ and denote by $C$ the effective conductance between the two sites. We prove
$$
                            \frac{Q}{1-Q}\le C
$$
in two regimes that allow extensively many arbitrarily strong interactions.

* **Any matching, every terminal pair.** Give any matching arbitrary magnitudes. Require $g_e\le1/1000$ on all remaining edges. The conclusion holds for all pairs simultaneously, including terminals adjacent to different strongly coupled pairs. A perfect matching is allowed. This works on every finite simple triangle-free graph of maximum degree at most four.
* **Networks of blocks.** Partition the vertices into connected blocks. The sum of the conductances leaving each block must be at most $1/10$. Suppose the blocks containing the terminals are distinct and have no direct link. Each block may be an arbitrary tree with arbitrary positive magnitudes. The result extends to trees of two-terminal networks and electrically well-connected pieces under [conditions (5)–(7)](blocks.md). It allows arbitrary series and parallel composition of the resulting networks, including addition of a direct terminal bond of any strength. The quotient graph can be any finite multigraph.

For example, on a square box let each horizontal row be a block with arbitrary positive horizontal couplings. Between consecutive rows distribute any total conductance at most $1/20$ across the vertical edges. The second result applies at any separation of at least two rows. With only the outgoing sum bound, even for completely unrestricted block interiors, we also obtain [exponential decay in the quotient distance](blocks.md#5-distance-decay-with-unrestricted-interiors).

These results leave the full assertion for arbitrary magnitudes open. For a common bounded background [Feng-Yuan Kuang, #8747](https://github.com/OpenRSI-Foundation/physics-commons/issues/8747) allows the much larger bound $3/20$ per edge with a possible unrestricted direct terminal bond. The new results concern different classes of magnitude assignments.

## Proof

1. [Reversing the effective interaction](closure.md). A scalar comparison extends under series and parallel composition. A cut with small total conductance controls the second moment of the hyperbolic sine of the effective interaction. We adapt [Pei's cut and composition methods, §§11.2–11.5](https://peabrane.github.io/files/pei-2026-dancing-with-frustration.pdf#page=144).
2. [Integrating whole blocks](blocks.md). Starting from the [single-site expansion in Kuang's proof](https://github.com/fykuang02/open-problem/blob/af0fb0a4d692b6ce4d12f7421a33941a0a2ffe23/problems/PC-15453/README.md), sum over connected sets of links. Inside the blocks, parity forces the factors that pay for traversing arbitrarily long chains of two-terminal networks. Compare the total charges to the energy of any test potential.
3. [Matching edges](matching.md). At most two links can directly connect the two terminal blocks in the remaining cases. Averaging over their signs together reveals a loss due to any difference between a link endpoint and the actual terminal. This compensates for the corresponding displacement of the electrical potential.

## Checks and credits

The proof is analytic. Run `python3 -IB -W error verify.py` with the Python standard library to reproduce [finite checks](check.txt). The [work log](log.md) records the scope and review. See [licenses](LICENSE.md).

Jacob Damböck initiated the project and authorized autonomous research and publication. OpenAI Codex (GPT-6, including collaborating agents) developed the new arguments, wrote the materials and performed the checks. No independent human verification is claimed.
