# GeneWeaver - First GPU Alignment Kernel

import numpy as np
from numba import cuda


@cuda.jit
def gpu_compare(genome, target, results):
    idx = cuda.grid(1)

    if idx < results.size:
        match = 1

        for j in range(target.size):
            if genome[idx + j] != target[j]:
                match = 0
                break

        results[idx] = match


def encode_sequence(sequence):
    mapping = {
        "A": 0,
        "C": 1,
        "G": 2,
        "T": 3
    }

    return np.array(
        [mapping[base] for base in sequence.upper()],
        dtype=np.int32
    )


def run_gpu_alignment(genome_sequence, target_sequence):

    if not cuda.is_available():
        print("CUDA GPU is not available.")
        return

    if len(target_sequence) > len(genome_sequence):
        print("Target sequence is longer than genome.")
        return

    genome = encode_sequence(genome_sequence)
    target = encode_sequence(target_sequence)

    total_positions = len(genome) - len(target) + 1

    results = np.zeros(total_positions, dtype=np.int32)

    d_genome = cuda.to_device(genome)
    d_target = cuda.to_device(target)
    d_results = cuda.to_device(results)

    threads_per_block = 128
    blocks_per_grid = (
        total_positions + threads_per_block - 1
    ) // threads_per_block

    gpu_compare[blocks_per_grid, threads_per_block](
        d_genome,
        d_target,
        d_results
    )

    results = d_results.copy_to_host()

    print("GPU Alignment Results:")

    for i in range(total_positions):
        if results[i] == 1:
            print("Match found at position:", i)


if __name__ == "__main__":

    genome = "ATCGATCGGCTA"
    target = "ATCG"

    run_gpu_alignment(genome, target)
