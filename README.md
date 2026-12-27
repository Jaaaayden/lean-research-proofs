# Lean proofs of research statements

Lean 4 proofs, written by an AI prover, of two kinds of statement:

- **Formal Conjectures statements** from
  [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) that are marked
  `research solved` but proved there only with `sorry`.
- **Research lemmas** stated in Lean by other people, with a written proof or a paper behind them
  and no known Lean proof when they were picked: Prove2Me missions from
  [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures) and open theorems of
  [Formalpedia](https://github.com/prove2me/formalpedia).

Each statement and its definitions are copied from its source. The proofs are checked by Lean's
kernel and by [Comparator](https://github.com/leanprover/comparator). The collection grows as the
harness finds more.

I hope to slowly but surely improve this harness, not only in the hopes of discovering something
cool, but to also just look at and appreciate what's out there in the world of mathematics.
Shockingly, some of these conjectures are quite intuitive to understand despite their immense
complexity to prove.

"This harness" is the automated Lean proving harness that wrote every proof here (see
[How the proofs are made](#how-the-proofs-are-made)).

## Catalog

The Statement links go to the Lean statement at a fixed commit.

<!-- catalog:start -->
| Result | Theorem | Statement | Source |
|---|---|---|---|
| [Erdős problem 12](https://www.erdosproblems.com/12) | `Erdos12.erdos_12.variants.erdos_sarkozy_density_0` | [A set with no distinct a, b, c such that a ∣ b + c and b, c > a has natural density 0](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/12.lean) | Erdős–Sárközy 1970 |
| [Erdős problem 357](https://www.erdosproblems.com/357) | `Erdos357.erdos_357.variants.infinite_set_lower_density` | [A sequence whose consecutive sums are all distinct has lower density 0](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/357.lean) | cited in FC as Hegyvári 1986 |
| [Erdős problem 413](https://www.erdosproblems.com/413) | `Erdos413.erdos_413.variants.bigOmega_largest_barrier_lt_100k` | [The largest Ω-barrier below 10⁵ is 99840](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/413.lean) | Selfridge (computation) |
| [Erdős problem 627](https://www.erdosproblems.com/627) | `Erdos627.erdos_627.variants.lower` | [max χ(G)/ω(G) over n-vertex graphs ≥ (1/4 − ε) n / (log₂ n)²](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/627.lean) | Erdős 1967 |
| [Erdős problem 856](https://www.erdosproblems.com/856) | `Erdos856.erdos_856.variants.erdos_upper` | [f_k(N) ≪ log N / log log N for lcm-pattern-free harmonic sums](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/856.lean) | Erdős 1970 |
| [Liang's slice-period conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/c55315795107a6066f6203446ec8d0b6c2398fc2/results/liang-slice-period) | `Prove2MeLiang03102.exact_periods` | [In the three-heap slice of game 0.3102 with one heap fixed at two, the least diagonal period is 4 and the least edge period is 5](https://github.com/1337isnot1337/solved-conjectures/blob/c55315795107a6066f6203446ec8d0b6c2398fc2/integrations/prove2me/missions/liang-slice-period/exact-periods.lean) | conjecture from Liang, arXiv:2611.29198 |
| [Liang's slice-period conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/c55315795107a6066f6203446ec8d0b6c2398fc2/results/liang-slice-period) | `Prove2MeLiang03102.bulk_formula_and_failure` | [For m ≥ 12 the position (2, m, m+g) loses exactly when g = 2 and m ≡ 0, 1 (mod 4), or g ≥ 3 and g ≡ 2 (mod 5); period five fails at arbitrarily large positions](https://github.com/1337isnot1337/solved-conjectures/blob/c55315795107a6066f6203446ec8d0b6c2398fc2/integrations/prove2me/missions/liang-slice-period/goal.lean) | conjecture from Liang, arXiv:2611.29198 |
| [Multicolor Steiner triple system sail problem](https://github.com/1337isnot1337/solved-conjectures/tree/c55315795107a6066f6203446ec8d0b6c2398fc2/results/multicolor-steiner-sail) | `Prove2MeMulticolorSteinerSails.linear_threshold` | [For fixed t there is C with n ≤ C · a^(2 − 2^(−t)) for every linear triple system on n points with independence number at most a and a t-colouring of its blocks with no monochromatic sail](https://github.com/1337isnot1337/solved-conjectures/blob/c55315795107a6066f6203446ec8d0b6c2398fc2/integrations/prove2me/missions/multicolor-steiner-sail/linear-threshold.lean) | question of Granath–Gyárfás–Hardee–Watson–Wu |
| [de Berg–Sadhukhan–Spieksma's stable domination threshold](https://github.com/1337isnot1337/solved-conjectures/tree/c55315795107a6066f6203446ec8d0b6c2398fc2/results/de-berg-sadhukhan-spieksma-stable-domination-threshold) | `Prove2MeStableDominationThreshold.degree_two_scheme` | [For every ε > 0 a deterministic strategy keeps a dominating set within (1 + ε) of optimum on graphs of maximum degree two, with a number of changes per arrival bounded independently of the graph](https://github.com/1337isnot1337/solved-conjectures/blob/c55315795107a6066f6203446ec8d0b6c2398fc2/integrations/prove2me/missions/de-berg-sadhukhan-spieksma-stable-domination-threshold/goal.lean) | question of de Berg–Sadhukhan–Spieksma, arXiv:2412.13358 |
| [Erdős's bounded blocking-set problem (a case of Erdős problem 1159)](https://github.com/1337isnot1337/solved-conjectures/tree/c55315795107a6066f6203446ec8d0b6c2398fc2/results/erdos-bounded-blocking-set) | `Prove2MeErdosBlockingTranslationPlanes.spread_plane_bound` | [For a spread of e-dimensional subspaces of a 2e-dimensional space over a field of order p^d, some point set meets every line of the translation plane at least once and at most a bound depending only on p and e when d ≥ e + 1](https://github.com/1337isnot1337/solved-conjectures/blob/c55315795107a6066f6203446ec8d0b6c2398fc2/integrations/prove2me/missions/erdos-bounded-blocking-set/goal.lean) | a case of Erdős problem 1159 |
| [DNNProj.lemma_1 on prove2.me](https://prove2.me/theorems/4ac2783d-09c1-4fa5-bd9e-9a1d1ddded45) | `DNNProj.lemma_1` | [Under the paper's standing assumptions, ℱx takes the same value at every optimal solution x of problem (9)](https://prove2.me/theorems/4ac2783d-09c1-4fa5-bd9e-9a1d1ddded45) | Cui–Liang–Sun–Toh, arXiv:2009.11272v2, Lemma 1 |
| [Elizalde–Rivera–Zhuang’s big-descent Schur-positivity conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erz-big-descent-schur) | `Prove2MeBigDescentSchurPositivity.all_avoidance_lengths` | [Nonnegative Schur expansion stable in the number of variables](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erz-big-descent-schur/goal.lean) | Elizalde, Rivera and Zhuang, Counting Pattern-Avoiding Permutations by Big Descents, Conjecture 4.9 |
| [Fractional general position conjecture for square grids](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/fractional-general-position-square-grids) | `Prove2MeFractionalGrid.exact_fractional_value` | [Exact square-grid value with the source parity thresholds](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/fractional-general-position-square-grids/goal.lean) | General position survey, arXiv:2501.19385v5, Theorem 5.37 and Conjecture 5.38 |
| [Charlton et al.’s distinct D’Arcais zeros question](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/darcais-distinct-right-half-plane-zeros) | `Prove2MeDArcaisDistinctZeros.infinitely_many_distinct_zeros` | [Infinitely many distinct values in the right half-plane](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/darcais-distinct-right-half-plane-zeros/goal.lean) | Charlton, Heim, Neuhauser, Stumpenhusen and Tröger, A Positive Proportion of the Reduced D’Arcais Polynomials is not Hurwitz, §4 |
| [Chern–Fu–Lin’s joint Eulerian equidistribution conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/chern-fu-lin-joint-eulerian) | `Prove2MeJointEulerian.joint_equidistribution` | [Equality of every bivariate Eulerian coefficient](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/chern-fu-lin-joint-eulerian/goal.lean) | Chern–Fu–Lin, arXiv:2209.12137, Conjecture 6.2 |
| [Chen’s parity-free exact-one-marker conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/chen-parity-free-exact-one-marker) | `Prove2MePrescribedPairCongestion.packing_or_cover` | [Half-integral packing or uniform transversal](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/chen-parity-free-exact-one-marker/goal.lean) | Shuyan Chen, Problem 6.5, first question |
| [Roos–Seiringer’s conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/roos-seiringer-kernel) | `Prove2MeRadialDirichlet.positive_kernel` | [Strict positivity for all positive radii and the continuous value at zero](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/roos-seiringer-kernel/goal.lean) | Barbara Roos and Robert Seiringer, BCS Critical Temperature on Half-Spaces, §5 after Lemma 5.1 |
| [de Joannis de Verclos’s projective rigidity conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/de-verclos-projective-rigidity) | `Prove2MeProjectiveRigidity.projective_equivalence` | [Projectivity from equality of all finite order-type laws](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/de-verclos-projective-rigidity/goal.lean) | Goaoc, Hubard, de Joannis de Verclos, Sereni and Volec, Limits of Order Types, Conjecture 5; de Joannis de Verclos thesis, Conjecture 1.38 |
| [Braun–Bruegge’s minimum facet conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/braun-bruegge-minimum-facets) | `Prove2MeBraunBrueggeMatching.sharp_matching_bound` | [Bound and equality at the exact maximum matching size](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/braun-bruegge-fixed-matching-facets/goal.lean) | Braun and Bruegge, Facets of Symmetric Edge Polytopes for Graphs with Few Edges, refinement of Conjecture 2(3)–(4) |
| [Barrett–Evans–Hall–Kempton’s spectrally extreme graph conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/barrett-evans-hall-kempton-se) | `Prove2MeWeightedComplement.weighted_sharp_bound` | [Sharp weighted inequality and classification below one](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/weighted-complement-connectivity/goal.lean) | Barrett–Evans–Hall–Kempton, arXiv:2201.04225, Conjecture 6 and its equality remark |
| [Erdős’s four-cycle threshold conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-85-four-cycle-threshold) | `Prove2MeErdos85AffinePolarityBarrier.affine_deletion_barrier` | [Every regular four-cycle-free graph requires superlinear deletion distance](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-85-four-cycle-threshold/goal.lean) | Erdős Problem 85, regular candidates and affine polarity partial theorem |
| [Pantone–Bóna’s asymptotic conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/pantone-bona-asymptotic) | `Prove2MeLargestTerminalAvoidance.all_pattern_lengths` | [Largest-terminal asymptotic for every fixed length](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/pantone-bona-asymptotic/all-pattern-lengths.lean) | Bóna and Pantone, Permutations avoiding sets of patterns with long monotone subsequences, Conjecture 6.4 |
| [Pula–Song–Wanless conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/pula-song-wanless) | `Prove2MePermanentFace.cohesive_below_threshold` | [Full-support minimizer below the threshold](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/pula-song-wanless-permanent-threshold/cohesive-below-threshold.lean) | Pula–Song–Wanless, Minimum permanents on two faces of the polytope of doubly stochastic matrices, Conjecture 2.1 |
| [Blitvić–Kammoun–Steingrímsson packing cutoff question](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/blitvic-kammoun-steingrimsson-packing-cutoff) | `Prove2MeBKSPackingCutoff.delayed_divergence` | [Agreement through L and exact divergence at L+1](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/blitvic-kammoun-steingrimsson-packing-cutoff/goal.lean) | Blitvić–Kammoun–Steingrímsson, Part I, §7 item 8 and Definition 2.6 |
| [Erdős–Hammer convex-subset problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-hammer-838) | `Prove2MeErdosHammerConvexDensities.extremal_density` | [Minimum limiting density has decay exponent at least one half](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-hammer-838/extremal-density.lean) | Erdős–Hammer problem and Goaoc et al., arXiv:1811.02236, Proposition 17 |
| [Erdős–Hajnal’s ordinal-square chromatic problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-hajnal-ordinal-square-chromatic) | `Prove2MeErdosHajnalMixedOrdinalChromatic.mixed_orders` | [Two successive cardinals and the exact mixed ordinal powers](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-hajnal-ordinal-square-chromatic/goal.lean) | Erdős–Hajnal, Erdős Problem 919, later conditional mixed-order classification |
| [Fan’s interval Riesz capacity-ratio conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/fan-interval-riesz-capacity) | `Prove2MeIntervalRieszCapacityRatios.sharp_ratio` | [The full one-dimensional range and both equality cases](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/fan-interval-riesz-capacity/goal.lean) | Fan, Riesz capacity ratios with negative exponents, Conjecture 4.1, and Clark–Laugesen Conjecture 12 |
| [Erdős's triangle-free bipartization conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-23-vega) | `Prove2MeErdos23VegaTemplate.sparse_improvement` | [Improved bound at edge mass at most 4/25](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-23-vega/sparse-improvement.lean) | Erdős Problem 23, Vega template and the ordered-core generalization |
| [Lambie-Hanson–Uhrik’s disjoint-type guessing problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/lambie-hanson-uhrik-disjoint-type-guessing) | `Prove2MeLambieHansonUhrikStrongGuessing.stationary_fibers` | [A single ladder system works for every bounded-parameter sequence and coloring](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/lambie-hanson-uhrik-disjoint-type-guessing/goal.lean) | Lambie-Hanson–Uhrik, Question 6.1 and Definition 2.6, later ZFC two-parameter theorem |
| [Steinerberger’s small-average eigenfunction norm question](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/steinerberger-small-average-eigenfunction-norms) | `Prove2MeSteinerbergerSmallAverageNorm.two_sphere_bound` | [Sharp cumulative growth with exponent 7/8 on the two-sphere](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/steinerberger-small-average-eigenfunction-norms/two-sphere-bound.lean) | Stefan Steinerberger, Some Open Problems, §43, second question, in the March 31, 2026 revision and §46, p. 46 in the archived January 6, 2025 revision |
| [Lángi–Wang’s disk-average question for convex tilings](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/langi-wang-convex-tiling) | `Prove2MeConvexTilingSideAverages.unbounded_upper_mean` | [An admissible tiling with arbitrarily large circular side averages](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/langi-wang-convex-tiling/unbounded-upper-mean.lean) | Lángi and Wang, The Honeycomb Conjecture in Normed Planes and an Alpha-Convex Variant of a Theorem of Dowker, journal Question 5.1, arXiv v4 Question 5.6 |
| [Steinerberger’s closed-geodesic compactness problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/steinerberger-closed-geodesic-compactness) | `Prove2MeSteinerbergerFlatTorusLength.unstable_length` | [Explicit higher-dimensional analytic family with exact growing optimal length](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/steinerberger-flat-torus-length/unstable-length.lean) | Stefan Steinerberger, Question 1.3, positive higher-dimensional torus result and length obstruction |
| [Steinerberger’s one-sided delay rigidity conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/steinerberger-one-sided-delay-rigidity) | `Prove2MeSteinerbergerDelayPeriods.all_nonresonant_periods` | [Smooth counterexamples at every nonresonant period](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/steinerberger-one-sided-delay-rigidity/goal.lean) | Stefan Steinerberger, A rigidity phenomenon for the Hardy–Littlewood maximal function, §3.1 |
| [Steinerberger’s closed-geodesic compactness problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/steinerberger-closed-geodesic-compactness) | `Prove2MeSteinerbergerFlatTorusLength.exact_attainment` | [Attainment for every continuous periodic function](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/steinerberger-flat-torus-length/goal.lean) | Stefan Steinerberger, Question 1.3, positive higher-dimensional torus result and length obstruction |
| [Pantone–Bóna’s asymptotic conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/pantone-bona-asymptotic) | `Prove2MeLargestTerminalAvoidance.explicit_leading_term` | [Exact leading term for the original length-five conjecture](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/pantone-bona-asymptotic/goal.lean) | Bóna and Pantone, Permutations avoiding sets of patterns with long monotone subsequences, Conjecture 6.4 |
| [Erdős–Hajnal–Szemerédi independence-ratio problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-hajnal-szemeredi-independence) | `Prove2MeErdosHajnalVectorColoring.hall_separation` | [Hall ratio at most 4+ε with growing vector chromatic number](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-hajnal-szemeredi-independence/hall-separation.lean) | Erdős–Hajnal–Szemerédi, independence-ratio problem and the vector-coloring strengthening |
| [Lángi–Wang’s disk-average question for convex tilings](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/langi-wang-convex-tiling) | `Prove2MeConvexTilingSideAverages.lower_mean` | [Lower average at most six and infinitely many low-sided polygons](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/langi-wang-convex-tiling/goal.lean) | Lángi and Wang, The Honeycomb Conjecture in Normed Planes and an Alpha-Convex Variant of a Theorem of Dowker, journal Question 5.1, arXiv v4 Question 5.6 |
| [Charlton et al.’s distinct D’Arcais zeros question](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/darcais-distinct-right-half-plane-zeros) | `Prove2MeDArcaisDistinctZeros.positive_density_scale` | [Quantitative location on a set of indices of positive lower density](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/darcais-distinct-right-half-plane-zeros/positive-density-scale.lean) | Charlton, Heim, Neuhauser, Stumpenhusen and Tröger, A Positive Proportion of the Reduced D’Arcais Polynomials is not Hurwitz, §4 |
| [Erdős–Hajnal’s ordinal-square chromatic problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-hajnal-ordinal-square-chromatic) | `Prove2MeErdosHajnalMixedOrdinalChromatic.pure_powers` | [At regular κ only positive finite powers occur](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-hajnal-ordinal-square-chromatic/pure-powers.lean) | Erdős–Hajnal, Erdős Problem 919, later conditional mixed-order classification |
| [Han’s simultaneous spherical-harmonic saturation question](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/han-spherical-harmonic-saturation) | `Prove2MeHanSphericalHarmonics.simultaneous_bases` | [Simultaneous strong norm growth for a single choice of bases](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/han-spherical-harmonic-saturation/goal.lean) | Xiaolong Han, Problem 1 and equation (1.1) |
| [de Berg–Sadhukhan–Spieksma’s stable domination threshold](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/de-berg-sadhukhan-spieksma-stable-domination-threshold) | `Prove2MeStableDominationThreshold.subcubic_barrier` | [Linear recourse at a fixed tolerance on bipartite subcubic inputs](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/de-berg-sadhukhan-spieksma-stable-domination-threshold/subcubic-barrier.lean) | de Berg, Sadhukhan and Spieksma, concluding remarks on domination at fixed maximum degree |
| [Pula–Song–Wanless conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/pula-song-wanless) | `Prove2MePermanentFace.threshold_unique_minimizer` | [Unique permanent minimizer at and above the threshold](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/pula-song-wanless-permanent-threshold/goal.lean) | Pula–Song–Wanless, Minimum permanents on two faces of the polytope of doubly stochastic matrices, Conjecture 2.1 |
| [Currie's conjecture on complexity 2n+1 and critical exponent](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/currie-conjecture-19) | `Prove2MeCurrieMorphicWords.all_source_images` | [Exact complexity and unattained exponent for every listed morphism](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/currie-conjecture-19/goal.lean) | J. D. Currie, Words with factor complexity 2n+1 and minimal critical exponent, journal Conjecture 19, arXiv v3 Conjecture 1 |
| [Claesson–Dukes–Steingrímsson’s stack-sorting conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/claesson-dukes-steingrimsson-stack-sorting) | `Prove2MeStackSortingPassCount.count_at_most_n_minus_five` | [Exact formula at every order n≥8](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/claesson-dukes-steingrimsson-stack-sorting/goal.lean) | Claesson, Dukes and Steingrímsson, Permutations sortable by n−4 passes through a stack, Conjecture 2.4 |
| [Erdős–Granville–Pomerance–Spiro conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-granville-pomerance-spiro) | `Prove2MeDivisorSumPreimages.dominant_family_density` | [Natural density of the two dominant primes](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-granville-pomerance-spiro/dominant-family-density.lean) | Erdős–Granville–Pomerance–Spiro, Conjecture 4, and Erdős Problem 955 |
| [Malek's conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/malek-subpermanent) | `Prove2MeMalek.proper_degree_equality` | [Equality for every proper degree at least two](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/malek-subpermanent/proper-degree-equality.lean) | M. Malek’s endpoint conjecture; Cheon and Wanless, permanents survey, §5, p. 324; Minc Conjecture 3 discussion |
| [Builder–Blocker general position complexity conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/builder-blocker-general-position-complexity) | `Prove2MeBuilderBlockerGeneralPosition.both_starters` | [PSPACE-completeness when Builder starts and when Blocker starts](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/builder-blocker-general-position-complexity/goal.lean) | Klavžar, Tian and Tuite, arXiv Conjecture 5.5 and published Conjecture 11 |
| [Bogo–Li’s self-reciprocity conjecture for partial Hasse polynomials of Π₁₇](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/bogo-li-pi17-partial-hasse) | `Prove2MeHasseCoefficients.cartier_reciprocity` | [Coefficient reciprocity in the genus-two family of Bogo and Li](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/bogo-li-pi17-partial-hasse/goal.lean) | Bogo and Li, Section 5.3 |
| [Counting planar unit distances by polynomial moments](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-unit-distance-moments) | `Prove2MeUnitPlane.dyadic_estimate` | [A fixed Gaussian interaction approximates the planar unit count](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-unit-dyadic/goal.lean) | OpenAI Codex, planar unit-distance moments, Theorem 2 |
| [The longest arithmetic progression in a random sumset](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/random-sumset-progressions) | `Prove2MeRandomSumsetAP.fixed_lengths` | [Fixed-length progression thresholds in random sumsets](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/random-sumset-progressions/goal.lean) | Noga Alon and Huy Tuan Pham, Random Cayley graphs and random sumsets, Section 5, p. 17 |
| [When is the regular simplex optimal for covering the sphere?](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/simplex-sphere-cover) | `Prove2MeSimplexCover.improve_ball_cover` | [Beating the simplex diameter in every dimension at least five](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/simplex-sphere-cover/goal.lean) | Kalai, Some old and new problems in combinatorial geometry I, §4.4 after Problem 4.5 |
| [Soukup’s complementary graph product problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/soukup-complementary-graph-product) | `Prove2MeSoukupInducedMatchingShortOrders.induced_matching` | [Every countable edge coloring contains an induced monochromatic infinite matching](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/soukup-induced-matching-short-orders/goal.lean) | Soukup, Problem 1.4, ZFC induced-matching and short ordinal comparison obstructions |
| [Malek's conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/malek-subpermanent) | `Prove2MeMalek.negative_transform` | [All-degree inequality for the negative endpoint transform](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/malek-subpermanent/goal.lean) | M. Malek’s endpoint conjecture; Cheon and Wanless, permanents survey, §5, p. 324; Minc Conjecture 3 discussion |
| [Steinerberger’s closed-geodesic compactness problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/steinerberger-closed-geodesic-compactness) | `Prove2MeSteinerbergerHyperbolicGeodesics.nonattaining_base_function` | [Positive unattained supremum, approximated by simple closed geodesics](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/steinerberger-hyperbolic-geodesic-nonattainment/goal.lean) | Steinerberger, Question 1.3, closed orientable hyperbolic surfaces |
| [Steinerberger’s small-average eigenfunction norm question](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/steinerberger-small-average-eigenfunction-norms) | `Prove2MeSteinerbergerSmallAverageNorm.optimal_cumulative_bound` | [Sharp cumulative growth with exponent 5/6](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/steinerberger-small-average-eigenfunction-norms/goal.lean) | Stefan Steinerberger, Some Open Problems, §43, second question, in the March 31, 2026 revision and §46, p. 46 in the archived January 6, 2025 revision |
| [Djellout–Yang’s exact √n-speed large-deviation conjecture for the Hayashi–Yoshida estimator](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/djellout-yang-hayashi-yoshida-ldp) | `Prove2MeTwoGapVariance.rayleigh` | [The asymmetric two-gap bound for the Hayashi–Yoshida estimator](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/djellout-yang-hayashi-yoshida-ldp/goal.lean) | Djellout and Yang, Conjecture 5.4 |
| [Akbari–Ghandehari–Hadian–Mohammadian’s commuting-graph conjecture for finite matrix rings](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/akbari-ghandehari-hadian-mohammadian-commuting-graphs) | `Prove2MeMatrixRingRecognition.recognition` | [Recognizing matrix rings by their commuting graphs](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/akbari-ghandehari-hadian-mohammadian-commuting-graphs/goal.lean) | Akbari, Ghandehari, Hadian and Mohammadian, On commuting graphs of semisimple rings, 2004, pp. 345–355 |
| [Erdős’s triangle degree-sum problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/erdos-1033-triangle-degree-sums) | `Prove2MeButterflyCut.sharp_cut_bound` | [The independent-set cut inequality for Erdős 1033](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/erdos-1033-triangle-degree-sums/goal.lean) | Erdős problem 1033, https://www.erdosproblems.com/1033 and Wouter CvB, Lemma 2 |
| [When do dense saturated graphs force twins?](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/tyomkyn-uzzell-twins) | `Prove2MeTwinDeficit.sharp_deficit` | [Sharp Turán deficits for twin-free saturated graphs](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/tyomkyn-uzzell-twins/goal.lean) | Tyomkyn and Uzzell, Problem 5.1 |
| [Parashar’s regular constituent conjecture for principal series of GLₙ(𝒪_ℓ)](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/parashar-gln-regular-principal-series) | `Prove2MeParasharRigidity.triangular` | [Two triangular rigidity statements for regular principal series](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/parashar-gln-regular-principal-series/goal.lean) | Parashar, Conjecture 1.3 |
| [Wang–Yang's conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/wang-yang) | `Prove2MeWangYangXiFixedIndexOscillation.fixed_index_oscillation` | [Infinite occurrences of each strict sign at every coefficient index](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/wang-yang/goal.lean) | Larry X. W. Wang and Neil N. Y. Yang, author manuscript, Conjecture 1.10 and equation (1) |
| [Mobile general position complexity](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/mobile-general-position-complexity) | `Prove2MeMobileGeneralPositionComplexity.mobile_cover_complexity` | [Threshold, prescribed start and completely mobile variants](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/mobile-general-position-complexity/goal.lean) | Klavžar and coauthors, Traversing a graph in general position, conclusions; General Position survey §6 |
| [Multicolor Steiner triple system sail problem](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/multicolor-steiner-sail) | `Prove2MeMulticolorSteinerSails.random_steiner_density` | [All colorings and all dense vertex subsets simultaneously](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/multicolor-steiner-sail/goal.lean) | Granath–Gyárfás–Hardee–Watson–Wu, multicolor sail question |
| [Barrett–Evans–Hall–Kempton’s dandelion conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/barrett-evans-hall-kempton-dandelion) | `Prove2MeDandelionConnectivity.sharp_connectivity_sum` | [Dandelion minimum among connected complementary pairs](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/barrett-evans-hall-kempton-dandelion/goal.lean) | Barrett, Evans, Hall and Kempton, arXiv:2201.04225, Conjecture 2 and Lemma 4.2 |
| [Billey–Konvalinka–Swanson’s tableau log-concavity conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/bks-tableau-log-concavity) | `Prove2MeTableauLogConcave.two_sided` | [How often do tableau counts fail log-concavity?](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/bks-tableau-log-concavity/goal.lean) | Billey, Konvalinka and Swanson, Conjecture 8.4 |
| [Merlini–Sala–Sala conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/merlini-sala-sala) | `Prove2MeLiTinyGrowth.unbounded_quarter_power_ratio` | [Unbounded quarter-power normalized tiny term](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/merlini-sala-sala/goal.lean) | Merlini, Sala and Sala, A numerical comment on the “tiny” oscillations and a heuristic “conjecture”, conclusion, and arXiv:1907.01903 introduction |
| [Billey–Konvalinka–Swanson’s tableau local limit conjecture](https://github.com/1337isnot1337/solved-conjectures/tree/1dc36524a2f8437779a91262b16cadeaba917b78/results/bks-tableau-local-limit) | `Prove2MeTableauLocal.uniform_bound` | [A uniform local limit for tableau major index](https://github.com/1337isnot1337/solved-conjectures/blob/1dc36524a2f8437779a91262b16cadeaba917b78/integrations/prove2me/missions/bks-tableau-local-limit/goal.lean) | Billey, Konvalinka and Swanson, Conjecture 8.5 |
<!-- catalog:end -->

None is new mathematics: each is a Lean proof of a result its source already claims. Some
statements are weaker than their title suggests, for example a side lemma, one direction or a
special case. Each entry's `formalization/*.yaml` says what is not covered (`description`,
`fidelity`).

Most of the Prove2Me mission proofs were also merged into solved-conjectures, in pull requests
[#1310](https://github.com/1337isnot1337/solved-conjectures/pull/1310),
[#2799](https://github.com/1337isnot1337/solved-conjectures/pull/2799),
[#2818](https://github.com/1337isnot1337/solved-conjectures/pull/2818),
[#2860](https://github.com/1337isnot1337/solved-conjectures/pull/2860),
[#2866](https://github.com/1337isnot1337/solved-conjectures/pull/2866),
[#2871](https://github.com/1337isnot1337/solved-conjectures/pull/2871),
[#2880](https://github.com/1337isnot1337/solved-conjectures/pull/2880) and
[#2884](https://github.com/1337isnot1337/solved-conjectures/pull/2884).

### Proved in Lean by someone else first

The prover did not see these proofs, but they were finished before the ones here:

<!-- prior:start -->
- `Erdos12.erdos_12.variants.erdos_sarkozy_density_0`: [lefttosolve2/open-math-agents #2761](https://github.com/lefttosolve2/open-math-agents/blob/390f1d0ddbd1aae9fb694cd62e88932ae628da6f/proofs/Erdos12.erdos_12.variants.erdos_sarkozy_density_0.lean), 2026-11-27
- `Erdos357.erdos_357.variants.infinite_set_lower_density`: [lefttosolve2/open-math-agents #436](https://github.com/lefttosolve2/open-math-agents/blob/978df88f7644f9b52ee54b524fc7a0f2afc52a73/proofs/Erdos357.erdos_357.variants.infinite_set_lower_density.lean), 2026-11-26
- `Erdos413.erdos_413.variants.bigOmega_largest_barrier_lt_100k`: [lefttosolve2/open-math-agents #58](https://github.com/lefttosolve2/open-math-agents/blob/5e8a98ebb43947b764adbb5fd9cd48b376c2f8f8/proofs/Erdos413.erdos_413.variants.bigOmega_largest_barrier_lt_100k.lean), 2026-11-26
- `Erdos627.erdos_627.variants.lower`: [lefttosolve2/open-math-agents #964](https://github.com/lefttosolve2/open-math-agents/blob/0e46dd695a39d0de3dcd8357677f2683e813629b/proofs/Erdos627.erdos_627.variants.lower.lean), 2026-11-27
- `Erdos856.erdos_856.variants.erdos_upper`: [lefttosolve2/open-math-agents #1907](https://github.com/lefttosolve2/open-math-agents/blob/9a92c7e829cd5720c50ac3ff7bd1d8548d9c138d/proofs/Erdos856.erdos_856.variants.erdos_upper.lean), 2026-11-27
- `Prove2MeHasseCoefficients.cartier_reciprocity`: [lefttosolve2/open-math-agents #96322](https://github.com/lefttosolve2/open-math-agents/pull/96322), 2026-11-30
- `Prove2MeTwoGapVariance.rayleigh`: [Prove2Me](https://prove2.me/theorems/724a6e0e-ff7c-5685-8b2d-a2d7161dba96), 2026-12-23
- `Prove2MeParasharRigidity.triangular`: [Prove2Me](https://prove2.me/theorems/1056f7c6-f3b3-5788-9e68-591be63810b8), 2026-12-23
<!-- prior:end -->

Last searched on 2026-12-25. Four more were also proved on [Prove2Me](https://prove2.me) at about
the same time, and which came first is not known: `exact_attainment`, `unstable_length`,
`sharp_cut_bound` and `extremal_density`. A proof missing from this list may still exist: no
single place records them all (see [Adding a proof](#adding-a-proof)).

### Contributed statement

[Formal Conjectures #8677](https://github.com/google-deepmind/formal-conjectures/pull/8677) (open)
adds the solved range 1 < α < 2 of [Erdős problem 1184](https://www.erdosproblems.com/1184) as
`erdos_1184.variants.alpha_lt_two`. It has a written derivation from known results and no Lean
proof yet, so it is not in the table.

### Held back

These are verified in the harness on Lean v4.33.1 but are not built here, for the reason given:

<!-- held:start -->
- `Prove2MeErdosHajnalVectorColoring.finite_vector_bound` (Erdős–Hajnal–Szemerédi independence-ratio problem): the proof uses Mathlib's positive-semidefinite kernel lemmas (`RKHS.posSemidef_tfae`), which were restated; 4 errors
- `Prove2MeChaudharyKhmiriMazhouda.local_derivative_bound` (Chaudhary–Khmiri–Mazhouda conjecture): at least 7 errors in its 3,808 lines after Mathlib changes
- `NeuralTD.Convergence.lemma_4_5` (NeuralTD.Convergence.lemma_4_5 on prove2.me): at least 7 errors after changes to Mathlib's measure theory (a renamed lemma, instances that are no longer found)
- `QMCBeyondHK.claim_3_3` (QMCBeyondHK.claim_3_3 on prove2.me): it builds and its axioms are standard, but Comparator cannot match it: its definitions include a lemma (`isLowOrder_finite`) whose proof uses `omega`, and the compiled proof names a private helper that differs between the Challenge module and the proof's copy of the definitions
- `QuadBogolyubov.lemma_D_8` (QuadBogolyubov.lemma_D_8 on prove2.me): one of its definitions (`rkOn`) no longer elaborates on the newer Mathlib, so the statement cannot be copied unchanged
<!-- held:end -->

Their catalog entries and definition files are already here; each needs its proof, its source's
definition or this repository's layout adapted first.

## Status boundary

- Each theorem is proved exactly as its source states it, with only the standard axioms
  (`propext`, `Classical.choice`, `Quot.sound`). Other parts of each problem are not claimed.
- Several entries prove a part of their result, not the whole of it: the sail bound is a
  supporting lemma, the domination theorem is the degree-two half of a threshold, and the
  blocking-set bound has content only for d ≥ e + 1. Each entry's
  `formalization/<Namespace>-<name>.yaml` says what is and is not covered (`description`,
  `fidelity`).
- The written proofs in solved-conjectures are that repository's own claims; some are marked
  there as awaiting independent review. A Lean proof here settles the Lean statement, not the
  rest of the written argument.
- Whether a statement matches its source is the part Lean cannot check. A separate AI agent
  compared 63 of the 67 with their sources; the other four (Erdős 357, 413 and 627, and
  `bulk_formula_and_failure`) are unchecked. No human has reviewed any yet. Details: each entry's `formalization/<Namespace>-<name>.yaml` (`fidelity`, `review`).
- For the entries added before 2026-12-25, the model had only the statement and its definitions.
  For most of the later ones it also had the source's written proof; each
  entry's `formalization/*.yaml` says which (`prompting_notes`).

## Layout

For a declaration `<Namespace>.….<name>`:

- `Challenge/<Namespace>/<name>.lean`: the statement and its definitions, importing only Mathlib.
  This is the file to audit.
- `Solution/<Namespace>/<name>.lean`: the same theorem, proved. It does not import the Challenge.
- `LeanResearchProofs/<Namespace>/<name>.lean`: the proof. `LeanResearchProofs/<Namespace>/Defs.lean`:
  the definitions that namespace's entries use, copied from the source.
- `comparator/<Namespace>-<name>.json`: what Comparator compares.
  `formalization/<Namespace>-<name>.yaml`: provenance, automation and review metadata
  ([formalization.yaml](https://github.com/mathlib-initiative/formalization.yaml) v0.4).
- `sources/<source>/…/Def_*.lean.txt`: the definition modules of the research lemmas, as their
  source has them. They are text files so that nothing compiles them; the Challenge and Defs
  files are generated from them with only the `import` lines removed.

`catalog.toml` lists every entry. `tools/gen_repo.py` (with `tools/gen_external.py` for the
research lemmas) and `tools/gen_meta.py` generate all of the above from it, plus `Audit.lean`,
`LeanResearchProofs.lean` and the lists in this README, so don't edit those by hand. Challenge and
Defs text come from one source, so the definitions match exactly.
`LeanResearchProofs/Density.lean` holds Formal Conjectures' `Set` density definitions. The layout
follows [PalomarTemplate](https://github.com/PalomarRegistry/PalomarTemplate), with one Comparator
configuration per entry.

## Adding a proof

1. Prove it with the harness. The accepted file lands in the harness's `results/proofs/`.
2. Check nobody proved it first. No single list is complete, so check all that apply:
   - Formal Conjectures statement, in the harness:
     `python -I tools/proof_sources.py fetch <dir>`, then
     `python -I tools/prior_proofs.py --decl <declaration> --index <dir>` (eleven sources,
     including open Formal Conjectures PRs, open-math-agents and the Palomar registry).
   - Mission statement, in the harness: `python -I tools/mission_prior.py --clone <clone> --names
     <declaration>` (solved-conjectures and open-math-agents).
   - Any statement with a page on prove2.me: search its full name at
     [prove2.me/formalpedia](https://prove2.me/formalpedia), which shows Open or Proved live. "Open"
     only means nobody has submitted a proof there.
   - If someone did, record it under the entry's `[entry.prior]`.
3. Add an `[[entry]]` to `catalog.toml` (copy one of the same kind; the field reference is at the
   top). For a research lemma, also put its definition modules under `sources/<source>/` as
   `.lean.txt`.
4. Regenerate: `python tools/gen_repo.py <harness repo> .`, then `python tools/gen_meta.py .`.
5. Run the checks below. If the newer toolchain breaks the proof, add an `[[entry.port_fixes]]`.
6. Open a PR. CI builds everything, audits axioms, validates the metadata and runs Comparator on
   the configs the PR can affect. Each push to `main` runs Comparator on every config.

## Checking it

Lean `v4.35.0-rc2`, Mathlib `v4.35.0-rc2`, Linux:

```text
lake exe cache get
lake build                            # all Challenge, Solution and proof modules
lake env lean Audit.lean              # one line per entry, each [propext, Classical.choice, Quot.sound]
python3 scripts/check-lean-sources.py # Palomar's module-header and file-size rules
./scripts/verify-comparator.sh        # Comparator on every comparator/*.json (needs bwrap)
ruby scripts/validate-formalization.rb formalization/Erdos627-lower.yaml   # per entry
```

For the research lemmas, `python tools/check_sources.py <harness repo> .` fetches each source at
its pinned commit and checks that the copied definition modules equal it and that the statement
the harness proved is the one the source states.

## How the proofs are made

Every proof was written by Claude Opus 5.5 or Claude Opus 5.6 (high effort) inside the harness;
each entry's `formalization/*.yaml` names the model. The prover has no web access and is never
given a paper. For most mission proofs it is given the source's written proof as a file. No human
wrote proof code. The harness has prompted the prover in two ways.

**One reply, one revision** (the Formal Conjectures statements). The prover has no tools.
It gets the Formal Conjectures file and returns a complete proof; the harness compiles it against
a locked copy of the statement and sends back Lean's errors for at most one revision.

**A tooled loop** (everything else). The prover works in sessions of 30 or 45 minutes inside
a workspace, through the harness's own tools and nothing else:

- `check` compiles its proof file exactly as the grader will assemble it.
- `scratch` runs throwaway Lean code after the problem's definitions (`#check`, `exact?`, small
  `#eval`s).
- `search` looks up names in Mathlib.
- File tools read and write flat files in the workspace; notes and drafts carry over between
  sessions.
- `python` runs Python in a sandbox with no network, for searching small cases and for
  generating long mechanical text. Nothing it computes is trusted.

Most of the first six proofs made this way took one session of 1 to 12 minutes. The blocking-set proof took a
second session that continued an unfinished file, and the second Liang statement started from the
accepted proof of the first. The later ones took one to eight sessions, each continuing the
last one's file. Each entry's `formalization/*.yaml` gives the sessions, tool calls
and cost.

**Acceptance is the same in both.** The tools only give the prover feedback. A proof counts only
when the harness's verifier, run on the final file, finds the statement unchanged, no `sorry`,
only the standard axioms, and a successful replay of every new declaration through Lean's kernel
in a separate process.

**Porting.** Accepted proofs are ported from Lean v4.33.1 (the toolchain of Formal Conjectures
and of both lemma sources) to v4.35.0-rc2; the edits needed are each entry's `port_fixes` and
`expose_helpers` in `catalog.toml`, mostly renamed Mathlib lemmas. No statement or definition is
edited. The build, the axiom audit and Comparator then check the ported proof here.

## License

Apache-2.0 (`LICENSE`). Statements, definitions and docstrings come from their sources, and
those files keep each source's notice:

- Formal Conjectures: Apache-2.0, © The Formal Conjectures Authors.
- Formalpedia: Apache-2.0, by its contributors on prove2.me, named in each statement's header.
- solved-conjectures: MIT, © 2026 Repository contributors; licence text in
  `third_party/solved-conjectures/LICENSE`.
