# GeneWeaver - CPU Performance Benchmark

import time


def find_matches(dna_sequence, target_sequence):

    matches = []

    target_length = len(target_sequence)

    for i in range(len(dna_sequence) - target_length + 1):

        current = dna_sequence[i:i + target_length]

        if current == target_sequence:
            matches.append(i)

    return matches


def main():

    print("===== GeneWeaver CPU Benchmark =====")

    dna_sequence = "ATCG" * 100000
    target_sequence = "ATCGATCG"

    print("DNA Sequence Length:", len(dna_sequence))
    print("Target Sequence:", target_sequence)

    start_time = time.perf_counter()

    results = find_matches(dna_sequence, target_sequence)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    print("\nBenchmark Results")
    print("-------------------------")
    print("Matches Found:", len(results))
    print("Execution Time:", round(execution_time, 6), "seconds")
    print("Processing Method: CPU")
    print("Benchmark Completed Successfully!")


if __name__ == "__main__":
    main()
