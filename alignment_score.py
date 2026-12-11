# GeneWeaver - DNA Alignment Scoring

def calculate_alignment_score(genome, target):

    match_score = 2
    mismatch_penalty = -1

    if len(genome) != len(target):
        raise ValueError("Sequences must have equal length.")

    score = 0
    matches = 0
    mismatches = 0

    for i in range(len(genome)):

        if genome[i] == target[i]:
            score += match_score
            matches += 1

        else:
            score += mismatch_penalty
            mismatches += 1

    print("===== DNA Alignment Score =====")
    print("Genome:", genome)
    print("Target:", target)
    print("Matches:", matches)
    print("Mismatches:", mismatches)
    print("Final Alignment Score:", score)

    return score


if __name__ == "__main__":

    genome = "ATCGATCG"
    target = "ATCGTTCC"

    calculate_alignment_score(genome, target)
