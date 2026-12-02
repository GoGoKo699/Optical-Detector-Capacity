# Scientific account

[Home](../README.md) · [Model](model.md) · [Sources](../references/RELATED_WORK.md)

A detector produces a classical record and determines which photon-number
coherences survive. The first question is how that choice changes communication
capacity. The next question is how much of that advantage a detector can recover by
jointly measuring a finite block while preserving its total photon number.
The reference analysis prices the prepared photons needed for coherent detection. The joint law combines width and stock in one detector model. The [model](model.md) defines the base
comparison; each resource extension states its additional operation and budget
constraints.

## From the optical channel to the detector comparison

Read the following pages in order. The counting and coherent branches meet at
the same inherited collective benchmark and the same mean signal budget.

| Page | Role in the argument |
|---|---|
| [Operational reduction](capacity_reduction.md) | Joint output degradation, arbitrary-encoder converse, inherited collective capacity, and exact counting reduction |
| [Counting bounds](counting_bounds.md) | Energy-only residual estimate and loss-dependent thinning converse, matched by a thermal-input construction |
| [Coherent measurements](coherent_measurements.md) | Complete finite phase POVM, purity identity, inherited quadratic design, and selection of one Fourier setting |
| [Uniform laws](uniform_laws.md) | Counting's half logarithm, the coherent full logarithm, the constant collective gap, and the certified finite comparison |
| [Qubit-to-optical bridge](qubit_optical_bridge.md) | A separate two-photon-cutoff example locating the first failure of the vacuum/one-photon counting optimum |

The cutoff in an achievable construction is not imposed on competing codes.
The two-photon example explicitly adds its own per-mode cutoff; it is not a
counting upper bound under the unrestricted mean-energy-only model.

## From one mode to number-preserving blocks

The [detector-width law](detector_width.md) divides the helper's measurement
into predetermined blocks of at most $`m`$ modes. The converse separates the
aggregate received photon count from the state within its number sector.
The matching construction uses a predetermined Fourier measurement inside
each collected-number sector. The law is uniform in block width and gives the
logarithmic width required for a bounded gap to the collective benchmark.

## From a coherent detector to a charged reference budget

The finite apparatus and its discarded systems belong to the channel. Keeping
them explicit connects a constructive detector to a capacity bound on every
allowed protocol.

| Page | Resource and proof mechanism |
|---|---|
| [Detector resources](detector_resources.md) | Explicit cutoff and accuracy bounds, complete classical-record accounting, and the record-capacity tradeoff |
| [Finite reference](finite_reference.md) | Established sine-reference and number-conserving lift for the prescribed Fourier gate; uniform gate error and photon exchange |
| [Direct reference bound](direct_reference.md) | Conditional shifted-sine entropy bounds the actual discarded reference; a linear initial mean stock suffices for communication |
| [Reference-width bounds](reference_width_bounds.md) | Separate local invariance permits conserved-number refinement; a residual variance estimate gives all-code spread and width bounds |
| [Reference-mean bounds](reference_mean_bounds.md) | A first absolute residual moment, conditional dither/Laplace entropy, and the direct construction give the complete mean-budget profile |

The last two converses require each effective helper effect to commute with
every local total $`N_{D_i}+N_{W_i}`$. They permit arbitrary endpoint codes and
initial references independent of the signal. The [detector-width law](detector_width.md)
uses block-total invariance on the collected signal modes. The mean-budget proof covers infinite reference variance;
variance alone would not establish that mean-energy conclusion.

## Price block width and reference stock together

The [joint capacity law](block_reference.md) gives the reference stock and width
tradeoff when each detector preserves its combined apparatus and collected-light
total. Within-sector structure supplies $`m-1`$ full logarithmic contributions
per block. A conserved-count estimate bounds the remaining contribution also
in the loss-limited regime $`E\gt1/b`$. The matching finite detector measures
a shared reference and collected modes together in each sector. The
[record-budget law](detector_resources.md) optimizes a separate resource.

## Attribution and verification

The collective optical capacity comes from the sister project
[Partial Monitoring Capacity](https://github.com/GoGoKo699/Partial-Monitoring-Capacity).
Its qubit counting optimum and strict product-versus-collective gap concern a
different input space and measurement comparison. The
[qubit-to-optical bridge](qubit_optical_bridge.md) explains the boundary before
the full optical rate comparison is made. Assistance,
coding, phase designs, and the conserving reference construction retain their
[primary-source attribution](../references/RELATED_WORK.md). The
[interpretation](interpretation.md) explains the physical scope and remaining
implementation questions.

The [verification account](../verification/README.md) maps finite calculations
to the written proofs. Rational certificates evaluate particular inequalities;
matrix tests check channel identities and complete complementary outputs.
The universal and asymptotic claims rely on the written arguments and the
cited coding theorems.
