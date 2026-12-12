# GeneWeaver - DNA Alignment Result Ranker

def calculate_score(genome, target):

    match_score = 2
    mismatch_penalty = -1

    score = 0
    matches = 0
    mismatches = 0

    for i in range(len(target)):
        if genome[i] == target[i]:
            score += match_score
            matches += 1
        else:
            score += mismatch_penalty
            mismatches += 1

    return score, matches, mismatches


def rank_alignments(genome, target):

    results = []

    genome = genome.upper()
    target = target.upper()

    if not genome or not target:
        print("DNA sequences cannot be empty.")
        return

    if any(base not in "ATCG" for base in genome + target):
        print("Invalid DNA sequence.")
        return

    if len(target) > len(genome):
        print("Target is longer than genome.")
        return

    for i in range(len(genome) - len(target) + 1):

        segment = genome[i:i + len(target)]

        score, matches, mismatches = calculate_score(
            segment, target
        )

        results.append({
            "position": i,
            "sequence": segment,
            "score": score,
            "matches": matches,
            "mismatches": mismatches
        })

    results.sort(key=lambda x: x["score"], reverse=True)

    print("===== DNA Alignment Ranking =====")

    for rank, result in enumerate(results, start=1):

        print(f"\nRank: {rank}")
        print("Position:", result["position"])
        print("Sequence:", result["sequence"])
        print("Score:", result["score"])
        print("Matches:", result["matches"])
        print("Mismatches:", result["mismatches"])

    return results


if __name__ == "__main__":

    genome = "ATCGATCGGCTA"
    target = "ATCG"

    rank_alignments(genome, target)
