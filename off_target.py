# GeneWeaver - CRISPR Off-Target Detection

def calculate_mismatches(target, candidate):

    if len(target) != len(candidate):
        return -1

    mismatches = 0

    for i in range(len(target)):

        if target[i] != candidate[i]:
            mismatches += 1

    return mismatches


def find_off_targets(dna_sequence, target_sequence, max_mismatches=1):

    results = []
    target_length = len(target_sequence)

    for i in range(len(dna_sequence) - target_length + 1):

        candidate = dna_sequence[i:i + target_length]

        mismatch_count = calculate_mismatches(
            target_sequence,
            candidate
        )

        if 0 < mismatch_count <= max_mismatches:

            results.append({
                "position": i,
                "sequence": candidate,
                "mismatches": mismatch_count
            })

    return results


def main():

    print("===== GeneWeaver Off-Target Detection =====")

    dna_sequence = "ATCGATCAATCG"
    target_sequence = "ATCG"

    print("DNA Sequence:", dna_sequence)
    print("Target Sequence:", target_sequence)

    results = find_off_targets(
        dna_sequence,
        target_sequence,
        max_mismatches=1
    )

    if results:

        print("\nPotential Off-Target Matches:")

        for result in results:

            print("Position:", result["position"])
            print("Sequence:", result["sequence"])
            print("Mismatches:", result["mismatches"])
            print("-------------------------")

    else:
        print("\nNo off-target matches found.")


if __name__ == "__main__":
    main()
