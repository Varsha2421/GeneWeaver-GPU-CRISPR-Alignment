# GeneWeaver - GPU Sequence Matcher

import numpy as np
from numba import cuda


@cuda.jit
def compare_sequences(genome, target, results):
    idx = cuda.grid(1)

    if idx < results.size:
        match = 1

        for j in range(target.size):
            if genome[idx + j] != target[j]:
                match = 0
                break

        results[idx] = match


def encode_sequence(sequence):
    mapping = {"A": 0, "C": 1, "G": 2, "T": 3}
    return np.array(
        [mapping[base] for base in sequence.upper()],
        dtype=np.int32
    )


def gpu_matcher(genome_sequence, target_sequence):

    if not cuda.is_available():
        print("CUDA GPU is not available.")
        return

    if len(target_sequence) > len(genome_sequence):
        print("Target sequence is longer than genome.")
        return

    genome = encode_sequence(genome_sequence)
    target = encode_sequence(target_sequence)

    positions = len(genome) - len(target) + 1
    results = np.zeros(positions, dtype=np.int32)

    d_genome = cuda.to_device(genome)
    d_target = cuda.to_device(target)
    d_results = cuda.to_device(results)

    threads = 128
    blocks = (positions + threads - 1) // threads

    compare_sequences[blocks, threads](
        d_genome,
        d_target,
        d_results
    )

    results = d_results.copy_to_host()

    print("Matching Positions:")

    found = False

    for i in range(positions):
        if results[i] == 1:
            print("Match found at position:", i)
            found = True

    if not found:
        print("No match found.")


if __name__ == "__main__":

    genome = "ATCGATCGGCTA"
    target = "GCTA"

    gpu_matcher(genome, target)
