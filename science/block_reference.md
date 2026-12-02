# Optical capacity with detector blocks and a charged phase reference

[Model](model.md) · [Detector-width law](detector_width.md) · [Local reference stock](reference_mean_bounds.md)

Joint detection can use two kinds of photon-number coherence. Modes in one block can exchange photons within a fixed total. A prepared reference can also supply coherence between different totals of the collected light. The capacity law below prices the block width and the initial reference stock together.

## Detector and budgets

Fix $`0\lt a\lt1`$, $`E\ge1`$, and $`0\le b\le\frac12\min\{a,1-a\}`$. Let $`c=1-a-b`$ and $`L=\min\{E,1/b\}`$, with $`1/0=\infty`$. As in the [base model](model.md), the vacuum splitter delivers the fractions $`a,b,c`$ to the receiver, inaccessible output, and helper, respectively. The mean signal budget is $`E`$ photons per original mode.

Partition the collected modes into predetermined disjoint blocks of at most $`m`$ modes. For block $`i`$, let $`D_i`$ be its collected optical systems and $`W_i`$ its apparatus. Include every number-bearing system available to its detector in $`W_i`$, with physical ground number zero. A permitted helper effect preserves each total

```math
T_i=N_{D_i}+N_{W_i}.
```

The apparatus starts independently of the entire encoded signal and logical reference, with no associated entangled resource supplied to either endpoint. Its average initial stock is at most $`M`$ photons per original mode, so $`\sum_i\langle N_{W_i}\rangle\le nM`$ for an $`n`$-mode code. The reference state may be mixed or correlated across apparatus blocks. The upper bound permits any normal effects that preserve every $`T_i`$. The lower bound uses separate predetermined block measurements with a fresh pure reference in each block. All endpoint quantum codes and reliable helper-to-receiver classical records are allowed.

## Joint capacity law

Write $`Q_{\le m}^{\rm ref}(E,b,M)`$ for the rate per original mode under these budgets. Uniformly over the stated domain, $`m\ge1`$, and $`M\ge0`$,

```math
\begin{aligned}
Q_{\le m}^{\rm ref}(E,b,M)
&=\left(1-\frac1m\right)\log_2 L
  +\frac1m D(L,M)+O_a(1),\\
D(L,M)
&=\min\!\left\{\log_2 L,\,
  \max\!\left\{\tfrac12\log_2 L,\log_2(M+1)\right\}\right\}.
\end{aligned}
```

Only the fixed received fraction $`a`$ enters the additive bounds. Both the separate block detector and the larger class of effects preserving every block total satisfy this law.

The $`m-1`$ within-sector contributions per block have the full logarithmic scale. The reference controls the remaining scalar contribution. For width two and fixed exponent $`\alpha`$ with $`\log_2(M+1)=\alpha\log_2 L+O(1)`$, the leading coefficient is $`3/4`$ through $`\alpha=1/2`$, then increases as $`(1+\alpha)/2`$ up to one. For example, $`M=L^{3/4}`$ gives coefficient $`7/8`$. At fixed width, a bounded rate gap to the collective benchmark requires and permits initial stock of order $`L`$. At zero stock the gap has leading term $`\log_2 L/(2m)`$. The case $`m=1`$ recovers the [local stock law](reference_mean_bounds.md) in its energy-driven domain and extends it to $`E\ge1/b`$.

## All-code reduction

Refine each helper effect by the joint spectral projectors of the conserved totals. The original receiver channel is recovered by forgetting the new labels, so the refinement gives a valid capacity upper bound. Write $`Y`$ for the refined record and $`R`$ for the logical reference.

The [joint degradation identity](capacity_reduction.md#joint-degradation-not-just-a-marginal-relation) of the splitter extends to any independent apparatus and its purification. Attenuating the receiver field $`B^n`$ with retention $`b/a`$ reproduces the inaccessible field $`Z^n`$ jointly with the helper and all other reference registers. It still does so after each refined helper filter. To see the coherent-information bound, retain the encoder environment and apparatus purification and realize an outcome by a square-root filter. The purified conditional state has the form $`R B^n Z^n F`$, where $`F`$ collects those environments and the unresolved filter output. Degrading $`B^n`$ supplies another field with the same marginal with $`F`$ as $`Z^n`$. Weak monotonicity gives $`S(F|Z^n,Y)\ge0`$. Conditional purity then implies

```math
I(R\rangle B^nY)\le S(B^n|Y)-S(Z^n|Y).
```

Use $`B_i,Z_i`$ for the respective outputs from the modes in block $`i`$. For each outcome, product attenuation contracts total correlation. Thus the right-hand side is at most the sum of block entropy differences $`S(B_i|Y)-S(Z_i|Y)`$. Coarsening $`Y`$ to the $`i`$th conserved total $`T_i`$ increases that block's difference by $`I(Y;B_i|T_i)-I(Y;Z_i|T_i)\ge0`$, by the same degradation. Finally let $`\Delta_B,\Delta_Z`$ dephase in total number. They commute with attenuation in the sense $`\Delta_Z\mathcal L_{b/a}=\mathcal L_{b/a}\Delta_B`$. The entropy increase from dephasing is relative entropy to the dephased state. Its contraction gives, after each conditioned $`T_i`$,

```math
S(B_i|T_i)-S(Z_i|T_i)
\le S(\Delta_B B_i|T_i)-S(\Delta_Z Z_i|T_i).
```

Finite mean makes all displayed averaged output entropies finite. The same holds for the purified conditional entropy bounds by the argument in the [arbitrary-encoder converse](capacity_reduction.md#collective-converse-with-arbitrary-encoders). For a general normal record, apply the argument to finite partitions of the original record, refined by the exact countable totals. The conditional bound is uniform over these partitions. Conditional-entropy continuity on finite-dimensional $`R`$ permits the full original record. Decoder data processing and the same continuity bound for a high-fidelity transmitted logical state give the capacity converse.

## Bounds in one block

For a block of $`r`$ modes, let $`N,J,K,V`$ denote incident, received, collected, and inaccessible counts. Write $`H_{\rm ref}`$ for the apparatus count and $`T=K+H_{\rm ref}`$. Use $`e`$ and $`u`$ for the mean signal and reference stock per mode in that block, so $`\mathbb EN=re`$ and $`\mathbb E H_{\rm ref}=ru`$.

The commuting count marginal given $`N=n`$ is the ordinary multinomial of size $`n`$ and fractions $`a,b,c`$. This holds on every input state in the fixed-total sector by the [splitter covariance argument](detector_width.md#converse-one-count-and-its-number-sectors). The independent apparatus adds its count to $`K`$ in that marginal. Conditional on $`T`$, binomial thinning of $`J`$ with retention $`b/a`$ reproduces the distribution of $`V`$. In arguments using that thinning, $`J,V`$ are coupled by the degrading map. The actual splitter can have a different joint count law.

The dephased entropy difference splits into $`H(J|T)-H(V|T)`$ and the difference of conditional within-sector entropies. The sector dimension is $`d_r(j)=\binom{j+r-1}{r-1}`$. The [width proof](detector_width.md#converse-one-count-and-its-number-sectors) bounds the sector contribution by $`(r-1)\log_2(1+e)+O_a(r)`$ from mean occupancy. For clarity, its loss estimate also applies here. Conditioned on $`J=j,V=v`$ in the thinning coupling, the normalized attenuation map between sectors sends the maximally mixed state to the maximally mixed state. Relative entropy contraction bounds the entropy difference of that pair of sector states by $`\log_2[d_r(j)/d_r(v)]`$. Mixing the resulting $`V=v`$ states over $`j`$ only increases their entropy. The same thinning identity from the width proof gives

```math
\mathbb E\log_2\frac{d_r(J)}{d_r(V)}
\le (r-1)\log_2(a/b)
\qquad (b>0).
```

### Signal-energy bound on the scalar contribution

Set $`q=a/c`$ and $`A=a(a+c)/c`$. The [first-moment bound](reference_mean_bounds.md#an-all-code-bound-using-only-first-moments) applies to the block totals. Its conditional multinomial residual has $`\mathbb E[(J-qK)^2|N]=AN`$, so

```math
\mathbb E|J-qT|\le \sqrt{A r e}+q r u.
```

The incident and apparatus counts can both have infinite variance. Dither $`J`$ by an independent uniform variable on $`[-1/2,1/2]`$. At fixed $`T`$ its differential entropy equals $`H(J|T=t)`$ by disjoint unit intervals. Translate by $`qT`$ and apply the Laplace maximum-entropy bound and Jensen's inequality. Dropping the nonnegative loss entropy gives a scalar upper bound of $`\log_2(1+\sqrt{re}+ru)+O_a(1)`$.

### Loss bound on the scalar contribution

For $`b>0`$, use bins of increasing size for the received count. Define

```math
G_b(j)=\frac{2}{b}\left(\sqrt{1+bj}-1\right),
\qquad C_b=\left\lfloor G_b(J)\right\rfloor .
```

The inverse of $`G_b`$ is $`x\mapsto x+bx^2/4`$. At bin $`k`$ the inverse interval has length $`1+bk/2+b/4`$. Its number of integers is at most $`3\sqrt{1+bj}`$ for any $`j`$ in the bin, since $`\sqrt{1+bj}=1+bG_b(j)/2`$ and $`b\lt1`$. Thus the conditional entropy within the bins is at most $`\tfrac12\mathbb E\log_2(1+bJ)+\log_2 3`$.

On the thinning coupling, $`V`$ given $`J,T`$ has the binomial law with $`J`$ trials and retention $`b/a`$. By conditioning and the [binomial entropy lower bound](counting_bounds.md#uniform-binomial-entropy-bounds),

```math
H(V|T)\ge H(V|J,T)
\ge \tfrac12\mathbb E\log_2(1+bJ)-O_a(1).
```

Here $`b/a\le1/2`$, so the binomial variance is at least $`bJ/(2a)`$. The term from the bins cancels against the loss entropy, giving

```math
H(J|T)-H(V|T)\le H(C_b|T)+O_a(1).
```

Since $`G_b`$ is 1-Lipschitz and $`H_{\rm ref}\ge0`$,

```math
\mathbb E|C_b-G_b(qT)|
\le 1+qru+\mathbb E|G_b(J)-G_b(qK)|.
```

Use the physical joint marginal of $`J,K`$ for this residual. Its pointwise expression is

```math
|G_b(J)-G_b(qK)|
=\frac{2|J-qK|}{\sqrt{1+bJ}+\sqrt{1+bqK}}.
```

Condition on $`N=n`$. When $`J\ge an/2`$, the conditional contribution is bounded by $`2\sqrt{An}/\sqrt{1+ban/2}`$, using the original conditional second moment before restricting the numerator to this event. When $`J\lt an/2`$, the residual is at most $`2(1+q)n`$ and the binomial lower-tail probability is at most $`\exp(-an/8)`$ by the multiplicative Chernoff bound. Both contributions are bounded by $`C_a/\sqrt b`$, uniformly in $`n`$. Dither $`C_b`$ and translate by $`G_b(qT)`$ to get

```math
H(J|T)-H(V|T)\le \log_2(1+1/\sqrt b+ru)+O_a(1).
```

### Allocation across blocks

In the signal-energy bound put $`x=\log_2(1+e)`$ and $`z=\log_2(1+\sqrt e+u)`$. In the loss bound put $`x=\log_2(1/b)`$ and $`z=\log_2(1+1/\sqrt b+u)`$. The factors of $`r`$ inside the scalar logarithms cost at most $`\log_2 r`$. Adding sectors gives $`(r-1)x+z+O_a(r)`$. The independent bound $`rx+O_a(r)`$ follows in the energy case by dropping the loss entropy and using $`r g(ae)`$. In the loss case, forget the block flag and apply the [thermal-relative-entropy bound](capacity_reduction.md#thermal-reference-supplies-the-all-input-energy-bound), followed by $`g(ae)-g(be)\le\log_2(a/b)`$. Forgetting the flag increases the difference by data processing even after the matched output dephasings.

Combining the two bounds and using $`r\le m`$ gives

```math
(r-1)x+\min\{x,z\}
\le \min\!\left\{rx,\;r\left(1-\frac1m\right)x+\frac r m z\right\}.
```

Sum either upper bound over the blocks. Jensen's inequality applies with weights $`r/n`$ and the average constraints $`\sum_i r_i e_i\le nE`$, $`\sum_i r_i u_i\le nM`$. The functions defining $`x,z`$ are concave and monotone in their resource arguments. Choose the energy bound when $`L=E`$ and the loss bound when $`L=1/b`$. Up to additive constants, the resulting scalar logarithm is $`\max\{\frac12\log_2 L,\log_2(M+1)\}`$, capped at $`\log_2 L`$. This proves the claimed upper bound even if a code or apparatus allocates nearly all its resources to a small fraction of the blocks.

## Finite conserving detector

The [vacuum construction](detector_width.md#construction-a-fourier-measurement-within-each-sector) attains $`(1-1/(2m))\log_2 L-O_a(1)`$. For the reference branch, use independent thermal average inputs of mean $`L`$ in each of $`m`$ modes. Prepare one oscillator in the flat number superposition

```math
|\omega_s\rangle
=\frac1{\sqrt s}\sum_{h=0}^{s-1}|h\rangle,
\qquad
s=1+\lfloor m\min\{M,L\}\rfloor.
```

The stock per block is $`(s-1)/2\le mM`$. Begin the measurement by resolving $`T=t`$. A collected occupation vector with total $`K`$ contributes only if $`t-s+1\le K\le t`$ and then pairs with reference number $`t-K`$. On $`D`$ the sector projection acts as the window projector $`P_t`$ followed by an isometric embedding into $`DW`$, scaled by $`1/\sqrt s`$. This gives unnormalized operator-norm bounds

```math
\|\widetilde{\rho}_{BDW,t}\|_\infty\le \frac{\|\rho_{BD}\|_\infty}{s},
\qquad
0\le\widetilde{\rho}_{B,t}\le\frac{\rho_B}{s}.
```

The second bound follows because the partial trace over $`D`$ of the projected piece and its complement sums to $`\rho_B`$. Both original norms are at most $`C_a^m L^{-m}`$. In fact the $`B`$ marginal is a product of thermal states of mean $`aL`$, and $`BD`$ is unitarily equivalent to thermal states of mean $`(1-b)L`$ together with vacuum. The conditional $`DW`$ marginal is diagonal in the embedded occupation basis, since the original collected thermal marginal is diagonal.

For each $`t`$, apply a Fourier basis with a single predetermined fourth-root phase mask in that sector of $`DW`$. Extend the basis projectively on the rest of the conserved sector. The [phase-averaged purity identity](coherent_measurements.md#exact-phase-averaged-purity) supplies a mask whose mean receiver purity is at most the sum of the conditional $`B`$ and $`BDW`$ purities. A density operator's purity is at most its operator norm, so if $`p_t=\Pr(T=t)`$, this mean purity is at most $`2C_a^m L^{-m}/(s p_t)`$. Entropy dominates collision entropy. Jensen's inequality over the Fourier outcomes and averaging over $`t`$ give, for the full flag $`Y`$,

```math
S(B|Y)\ge m\log_2 L+\log_2 s-H(T)-O_a(m).
```

The sector basis and phase masks are fixed before transmission. The reference and collected output are measured jointly in a rank-one basis on the supported sectors. Conditioned on the complete flag, there is no unresolved reference system. The complementary channel on coded inputs contains $`Z`$ and a copy of the flag. Its conditional entropy obeys $`S(Z|Y)\le S(Z)=m g(bL)\le m g(1)`$.

The count entropy satisfies $`H(T)\le g(cmL+(s-1)/2)\le \log_2(mL+s+1)+O(1)`$. Since $`s\le1+mL`$ and $`s\ge (1+\min\{M,L\})/2`$, the block coherent information is at least

```math
(m-1)\log_2 L+\min\{\log_2 L,\log_2(M+1)\}-O_a(m).
```

The factor $`\log_2 m`$ in the count entropy is absorbed in this remainder. Take the better of the vacuum and paid-reference detectors, giving the lower bound in the joint law.

### Cutoff and coding order

Fix $`E,b,m,M`$ and the sector masks. Truncate the product thermal input to total photon number at most $`N_{\max}`$ and normalize. This gives strict slack in the signal budget. Its occupied helper totals are at most $`N_{\max}+s-1`$, and each such sector has finite dimension. Keep the corresponding finite sector measurements and one overflow effect for all higher totals. The overflow has zero probability on coded inputs. Number-preserving basis changes on the retained sectors followed by occupation measurement realize this POVM.

To compare the truncated input with the thermal one, use the full fixed measurement as an analysis device and adjoin the binary input-tail label to the flag. This label changes each conditional entropy by at most the binary entropy of the tail probability $`\delta`$. The contribution of each discarded optical tail entropy is at most $`\delta m g(\xi L/\delta)`$ for optical fraction $`\xi=a`$ or $`b`$, using its unconditional mean budget and the thermal entropy bound. These terms vanish as the cutoff grows, and the two finite-cutoff conditional entropies converge. The actual finite detector agrees with the analysis measurement on coded inputs. At each fixed cutoff, apply [energy-constrained quantum coding](capacity_reduction.md#attaining-the-collective-benchmark) to repeated uses of this fixed finite block channel. Increase the cutoff only after taking that coding limit.

## Resources and checks

This construction uses general coherent control within each finite total-number sector. It prices initial reference photons and the number of coherently measured signal modes. Laboratory gate synthesis, reference preparation work, reset, and coherent reference reuse across blocks remain separate resource questions. The [finite checks](../verification/README.md) verify the conserving detector and the count inequalities in small or discrete cases. The uniform converse and the coding construction supply the capacity statement.
