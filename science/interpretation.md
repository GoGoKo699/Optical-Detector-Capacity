# What the detector comparison means

[Home](../README.md) · [Model](model.md) · [Uniform result](uniform_laws.md)

## Counting keeps a number record, not all useful coherence

The received field and collected field share photon-number fluctuations. A count of the collected light estimates the original occupation, and the residual uncertainty has a square-root scale. The energy converse turns that intuition into an all-input bound through $`J-aK/c`$: its second moment depends only on mean input energy. A rare high-photon pulse cannot evade it by giving the original distribution a very large variance.

A coherent detector measures superpositions of different collected photon numbers. Its record does not first distinguish those alternatives and then forget them. The distinction is physical: classical coarse graining after a number measurement cannot undo its backaction. The finite phase POVM demonstrates that the remaining receiver entropy can instead grow with the full logarithmic scale.

## Two different meanings of collective quantum control

The coherent construction needs control across Fock levels of one oscillator. It does not need a joint operation across the collected modes from different channel uses. These are different resources. The receiver and sender still require arbitrary quantum block coding in both comparisons. The theorem does not replace the full communication system with independent single-mode encoders and decoders.

The measured mode is converted into a classical outcome; no helper quantum state reaches the receiver. Conversely, unrestricted classical processing of all exact count records is already allowed to the counting benchmark. Its lower performance is not caused by restricting classical computation or hiding count records.

## What number conservation leaves available within a block

A collected total $`K`$ leaves a whole set of possible occupations across a
block of modes. A detector can mix those occupations coherently while
preserving $`K`$. The [width law](detector_width.md) separates two
contributions to the rate. After accounting for inaccessible loss, the
aggregate counts contribute $`\frac12\log_2 L`$ per block. At width $`m`$,
the occupations within a number sector supply another $`(m-1)\log_2 L`$.
Together they give the coefficient $`1-1/(2m)`$ per original mode. The
uniform remainder gives a logarithmic block-width threshold for a bounded
additive rate gap.

A single fixed passive interferometer on each block followed by ordinary
occupation counting gives the same optimized rate as counting. Identical
vacuum splitters commute with this mixing across modes, so arbitrary endpoint
codes can absorb the corresponding input and receiver rotations. The
achieving detector uses general number-preserving control inside each
total-number sector.

## Relation to the qubit result

The earlier partial-monitoring project proves that counting is optimal over predetermined product helper POVMs for its vacuum/one-excitation qubit input. It explicitly does not extend that optimization to the full oscillator. The [two-photon bridge](qubit_optical_bridge.md) gives a certified failure already at cutoff two: a detector coherent between zero and two helper photons beats the global counting optimum under that same cutoff. The unrestricted optical comparison additionally allows the number of occupied levels to grow. Qubit counting optimality, a finite-cutoff counterexample, and an unbounded optical disadvantage are compatible statements with distinct quantifiers.

The earlier collective optical capacity is reused and attributed once. Environmental assistance, coherent superpositions of assistance outcomes, degradability, and energy-constrained coding are established methods. The present operational comparison is specified in [Related work](../references/RELATED_WORK.md), rather than claimed through a new name for those methods.

## Costs and scope

The energy parameter counts incident signal photons. The coherent individual-mode comparison supplies a phase reference and general detector control. The [quadratic-phase construction](coherent_measurements.md#quadratic-phases-reproduce-the-same-moments) replaces the original exponential phase family by quadratically many indexed effects. Selecting one setting gives linearly many coded outcomes and a quadratic phase followed by a finite Fock-space Fourier measurement. The [resource account](detector_resources.md) quantifies a sufficient cutoff and accuracy, the leading classical-record cost, and this Fourier stage's mean excitation change. Reference preparation, reset, and physical synthesis costs remain open; outcome compression alone does not determine practical hardware efficiency.

The [finite-reference realization](finite_reference.md) supplies the prescribed
Fourier gate using conserving sector controls and a finite prepared sine state.
The matching initial-stock scaling for uniformly implementing that gate is an
application of an established energy theorem. It is not a lower bound on every
measurement with the same output statistics or on every detector attaining the
optical communication rate. Fresh references preserve memorylessness; their
preparation work, reset, and repeated-use behavior require additional analysis.

The [direct entropy calculation](direct_reference.md) retains the rate guarantee
with fresh reference mean $`O(L+1)`$ by paying information left in the reference.
Under a stronger per-mode conservation contract, the
[reference converses](reference_width_bounds.md) limit all codes, including
coherent inputs and mixed encoders. The separate
[first-moment proof](reference_mean_bounds.md) also prices mean reference energy
without a variance assumption. In the energy-driven regime, linear initial mean
stock is sufficient and necessary for a bounded additive rate gap; the complete
mean-budget profile is determined to an additive constant.

The [joint width and stock law](block_reference.md) allows the detector to
exchange photons with its prepared reference while preserving the combined
block total. For fixed $`m`$, reference stock below the square-root scale
leaves the leading coefficient of the vacuum-reference width law unchanged.
Above that scale it reduces the residual scalar loss per block. A fixed-width
detector approaches the collective capacity within a bounded gap when its
stock reaches order $`\min\{E,1/b\}`$. Growing the width can reduce the
required stock, and logarithmic width suffices with vacuum. The construction
uses fresh references; repeated use of one coherent apparatus requires its
own analysis.

Photon counting is itself a non-Gaussian measurement. The separation is therefore not a no-go theorem for Gaussian measurements or a generic claim that non-Gaussian operations suffice. The constructed coherent POVM is one successful family; optimal Gaussian-helper capacity is not established here.

Vacuum auxiliary inputs, memoryless loss, accurate known fractions, unconditional transmission, and receiver-only classical assistance are consequential premises. Thermal background noise, a drifting phase reference, finite classical bandwidth, finite-block fidelity, and physical detector synthesis require separate analyses. No claim about their behavior is needed for the stated capacity theorem.
