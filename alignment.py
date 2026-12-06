# GeneWeaver - DNA Sequence Alignment

def find_matches(dna_sequence, target_sequence):

    matches = []

    sequence_length = len(target_sequence)

    for i in range(len(dna_sequence) - sequence_length + 1):

        current = dna_sequence[i:i + sequence_length]

        if current == target_sequence:
            matches.append(i)

    return matches


def main():

    print("===== GeneWeaver DNA Alignment =====")

    dna_sequence = "ATCGATCGATCG"
    target_sequence = "ATCG"

    print("DNA Sequence:", dna_sequence)
    print("Target Sequence:", target_sequence)

    results = find_matches(dna_sequence, target_sequence)

    if results:
        print("\nMatches found!")

        for position in results:
            print("Match found at position:", position)

    else:
        print("\nNo matches found.")


if __name__ == "__main__":
    main()
