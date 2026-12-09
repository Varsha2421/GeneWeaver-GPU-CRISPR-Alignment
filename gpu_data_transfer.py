# GeneWeaver - Transfer DNA Data to GPU

import numpy as np
from numba import cuda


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


def transfer_to_gpu(sequence):

    if not cuda.is_available():
        print("CUDA GPU is not available.")
        return

    dna_array = encode_sequence(sequence)

    print("Original DNA Sequence:", sequence)
    print("DNA Array:", dna_array)

    gpu_array = cuda.to_device(dna_array)

    print("\nDNA data transferred to GPU successfully!")

    copied_array = gpu_array.copy_to_host()

    print("Data copied back from GPU:", copied_array)


if __name__ == "__main__":

    dna_sequence = "ATCGATCGGCTA"

    transfer_to_gpu(dna_sequence)
