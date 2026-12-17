
import numpy as np


def encode_dna(sequence):
    mapping = {
        "A": 0,
        "T": 1,
        "C": 2,
        "G": 3
    }

    return np.array([mapping[base] for base in sequence.upper()])


def optimize_alignment(genome, target):
    genome_array = encode_dna(genome)
    target_array = encode_dna(target)

    target_length = len(target_array)

    if target_length == 0 or target_length > len(genome_array):
        print("Invalid sequence length.")
        return

    matches = np.lib.stride_tricks.sliding_window_view(
        genome_array, target_length
    )

    scores = np.sum(matches == target_array, axis=1)

    best_position = int(np.argmax(scores))
    best_score = int(scores[best_position])

    print("Best matching position:", best_position)
    print("Matching bases:", best_score)
    print("Total bases:", target_length)
    print("Optimized alignment score:", best_score)


genome = "ATCGATCGGCTA"
target = "GCTA"

optimize_alignment(genome, target)
