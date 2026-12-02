"""Finite regressions for the joint width and reference-stock proof."""

from collections import defaultdict
from itertools import product
from math import comb, e, floor, log2, sqrt
import unittest

import numpy as np

from test_detector_width import sector
from test_reference_mean import dither_absolute
from test_reference_width import entropy, shannon, splitter


TOL = 3e-11


def thermal_block_splitter(modes, cutoff, mean, a, b):
    """Purify the cutoff thermal input and split each mode into B, D, and Z."""
    occupations = [entry for total in range(cutoff + 1) for entry in sector(modes, total)]
    numbers = np.array([sum(entry) for entry in occupations])
    probabilities = (mean / (1 + mean)) ** numbers
    probabilities /= probabilities.sum()
    dimension = len(occupations)
    optical = splitter(a, b, 1 - a - b, cutoff + 1)
    amplitudes = np.zeros((dimension,) * 4, dtype=complex)
    for b_index, d_index, z_index, input_index in product(range(dimension), repeat=4):
        amplitude = sqrt(probabilities[input_index])
        for j, k, v, n in zip(occupations[b_index], occupations[d_index],
                              occupations[z_index], occupations[input_index]):
            amplitude *= optical[j, v, k, n]
        amplitudes[b_index, d_index, z_index, input_index] = amplitude
    return numbers, amplitudes


def selected_fourier_purity(purification, target):
    """Find a Fourier mask whose mean purity is at most the exact phase average."""
    dimension = purification.shape[1]
    labels = np.arange(dimension)
    fourier = np.exp(2j * np.pi * np.outer(labels, labels) / dimension) / sqrt(dimension)
    for phases in product((1, 1j, -1, -1j), repeat=dimension):
        measurement = fourier * phases
        branches = np.einsum("yh,bhzi->ybzi", measurement.conj(), purification)
        probabilities = np.sum(abs(branches)**2, axis=(1, 2, 3))
        np.testing.assert_allclose(probabilities, 1 / dimension, atol=TOL)
        conditioned = np.einsum("ybzi,yczi->ybc", branches, branches.conj()) * dimension
        purity = np.einsum("ybc,ycb->", conditioned, conditioned).real / dimension
        if purity <= target + TOL:
            np.testing.assert_allclose(measurement @ measurement.conj().T, np.eye(dimension), atol=TOL)
            return purity, np.mean([entropy(matrix) for matrix in conditioned])
    raise AssertionError("each finite phase ensemble must contain a mask below its average")


def normalized_count(j, b):
    # Rationalization avoids cancellation at small b*j.
    return 2 * j / (sqrt(1 + b*j) + 1)


def binomial(n, retention):
    return np.array([comb(n, k) * retention**k * (1 - retention)**(n-k) for k in range(n+1)])


def count_laws(input_atoms, stock_atoms, a, b):
    c = 1 - a - b
    received = defaultdict(lambda: defaultdict(float))
    inaccessible = defaultdict(lambda: defaultdict(float))
    residual = 0.0
    for n, weight in input_atoms:
        for k, collected_mass in enumerate(binomial(n, c)):
            conditioned_receiver = binomial(n-k, a/(1-c))
            conditioned_loss = binomial(n-k, b/(1-c))
            for j, mass in enumerate(conditioned_receiver):
                residual += (
                    weight * collected_mass * mass
                    * abs(normalized_count(j, b) - normalized_count(a*k/c, b))
                )
            for reference, stock_mass in stock_atoms:
                total = k + reference
                common_mass = weight * collected_mass * stock_mass
                for j, mass in enumerate(conditioned_receiver):
                    received[total][j] += common_mass * mass
                    inaccessible[total][j] += common_mass * conditioned_loss[j]
    return received, inaccessible, residual


def conditional_entropy(laws):
    return sum(sum(entries.values()) * shannon(np.array(list(entries.values())) / sum(entries.values()))
               for entries in laws.values())


class BlockReferenceTests(unittest.TestCase):
    def test_exact_conserving_splitter_measurement_and_purity(self):
        for modes, cutoff, reference_levels, a, b in (
            (1, 3, 1, .36, .06), (1, 3, 3, .36, .06),
            (2, 2, 2, .61, .12), (2, 2, 3, .36, 0.),
        ):
            with self.subTest(modes=modes, cutoff=cutoff, reference_levels=reference_levels, a=a, b=b):
                numbers, split = thermal_block_splitter(modes, cutoff, 2, a, b)
                dimension = len(numbers)
                joint = split.reshape(dimension**2, -1)
                joint = joint @ joint.conj().T
                receiver = np.trace(joint.reshape((dimension,)*4), axis1=1, axis2=3)
                norm_joint = np.linalg.eigvalsh(joint)[-1]
                purity_entropy = receiver_entropy = label_entropy = probability_sum = 0.0
                for total in range(cutoff + reference_levels):
                    in_sector = (numbers <= total) & (numbers > total - reference_levels)
                    sector_size = np.count_nonzero(in_sector)
                    # Each collected basis vector is paired with the reference level total-K.
                    projected = split[:, in_sector] / sqrt(reference_levels)
                    joint_factor = projected.reshape(dimension * sector_size, -1)
                    joint_projected = joint_factor @ joint_factor.conj().T
                    probability = float(np.trace(joint_projected).real)
                    self.assertGreater(probability, 0)
                    probability_sum += probability
                    label_entropy -= probability * log2(probability)
                    tensor = joint_projected.reshape(dimension, sector_size, dimension, sector_size)
                    receiver_projected = np.trace(tensor, axis1=1, axis2=3)
                    helper_projected = np.trace(tensor, axis1=0, axis2=2)
                    np.testing.assert_allclose(helper_projected, np.diag(np.diag(helper_projected)), atol=TOL)
                    bounded_difference = receiver / reference_levels - receiver_projected
                    self.assertGreaterEqual(np.linalg.eigvalsh(bounded_difference)[0], -TOL)
                    self.assertLessEqual(np.linalg.eigvalsh(joint_projected)[-1], norm_joint / reference_levels + TOL)

                    diagonal_receiver_blocks = [tensor[:, k, :, k] for k in range(sector_size)]
                    purity_bound = (
                        np.linalg.norm(receiver_projected)**2 + np.linalg.norm(joint_projected)**2
                        - sum(np.linalg.norm(block)**2 for block in diagonal_receiver_blocks)
                    ) / probability**2
                    purity, conditional_entropy_b = selected_fourier_purity(
                        projected / sqrt(probability), purity_bound
                    )
                    purity_entropy -= probability * log2(purity)
                    receiver_entropy += probability * conditional_entropy_b

                self.assertAlmostEqual(probability_sum, 1.0, places=13)
                self.assertGreaterEqual(receiver_entropy, purity_entropy - TOL)
                norm_receiver = np.linalg.eigvalsh(receiver)[-1]
                norm_lower = log2(reference_levels) - label_entropy - log2(norm_joint + norm_receiver)
                self.assertGreaterEqual(purity_entropy, norm_lower - TOL)

    def test_loss_count_binning_and_thinning_with_rare_number_tails(self):
        for a, b, rare_signal, rare_stock in (
            (.36, .06, 120, 3_000), (.61, .12, 150, 10_000), (.42, .001, 160, 20_000),
        ):
            with self.subTest(a=a, b=b, rare_signal=rare_signal, rare_stock=rare_stock):
                signals = ((0, .75 - 1/rare_signal), (3, .25), (rare_signal, 1/rare_signal))
                reference = ((0, 1 - 1/rare_stock), (rare_stock, 1/rare_stock))
                received, lost, residual = count_laws(signals, reference, a, b)
                ratio = a / (1 - a - b)
                max_j = max(j for entries in received.values() for j in entries)
                thinning = np.zeros((max_j+1, max_j+1))
                for j in range(max_j+1):
                    thinning[:j+1, j] = binomial(j, b/a)
                bins = defaultdict(lambda: defaultdict(float))
                spacing = 0.0
                dithered_moment = 0.0
                for t, states in received.items():
                    p_j = np.array([states.get(j, 0.0) for j in range(max_j+1)])
                    p_loss = np.array([lost[t].get(j, 0.0) for j in range(max_j+1)])
                    np.testing.assert_allclose(thinning @ p_j, p_loss, atol=TOL)
                    for j, p in states.items():
                        bin_index = floor(normalized_count(j, b))
                        self.assertLessEqual(1 + b * (2*bin_index+1) / 4 + 1, 3 * sqrt(1 + b*j))
                        bins[t][bin_index] += p
                        spacing += p * log2(1+b*j) / 2
                        dithered_moment += p * dither_absolute(bin_index - normalized_count(ratio*t, b))

                self.assertAlmostEqual(sum(sum(entries.values()) for entries in received.values()), 1, places=12)
                h_bin = conditional_entropy(bins)
                self.assertLessEqual(conditional_entropy(received), h_bin + spacing + log2(3) + TOL)
                loss_constant = max(0, log2(2*a) / 2)
                self.assertGreaterEqual(conditional_entropy(lost), spacing - loss_constant - TOL)
                self.assertLessEqual(h_bin, log2(2*e*dithered_moment) + TOL)
                self.assertLessEqual(dithered_moment, 1.25 + ratio + residual + TOL)

    def test_nonuniform_width_and_stock_allocation(self):
        sizes = np.array([1, 3, 3, 7])
        signal = np.array([0, .1, 81, 1e3])
        stock = np.array([1e5, .2, 1, 0])
        width = max(sizes)
        average_energy = np.average(signal, weights=sizes)
        average_stock = np.average(stock, weights=sizes)
        for loss in (0., .01):
            if loss == 0:
                x = np.log2(1+signal)
                z = np.log2(1+np.sqrt(signal)+stock)
                pooled_x = log2(1+average_energy)
                pooled_z = log2(1+sqrt(average_energy)+average_stock)
            else:
                x = np.full(len(sizes), log2(1/loss))
                z = np.log2(1+1/sqrt(loss)+stock)
                pooled_x = log2(1/loss)
                pooled_z = log2(1+1/sqrt(loss)+average_stock)
            direct = np.sum((sizes-1)*x + np.minimum(x, z)) / sizes.sum()
            pooled = (1-1/width)*pooled_x + min(pooled_x, pooled_z)/width
            self.assertLessEqual(direct, pooled + TOL)


if __name__ == "__main__":
    unittest.main()
