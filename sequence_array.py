# GeneWeaver - DNA Sequence Array Conversion

import numpy as np


def convert_to_array(dna_sequence):

    dna_array = np.array(list(dna_sequence))

    return dna_array


def main():

    print("===== GeneWeaver DNA Array Processing =====")

    dna_sequence = "ATCGATCGATCG"

    print("Original DNA Sequence:", dna_sequence)

    dna_array = convert_to_array(dna_sequence)

    print("\nDNA NumPy Array:", dna_array)

    print("Array Length:", len(dna_array))

    print("Array Shape:", dna_array.shape)

    print("\nDNA Array Conversion Completed!")


if __name__ == "__main__":
    main()
