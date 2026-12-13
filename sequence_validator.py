
def validate_dna(sequence):
    valid_bases = "ATCG"

    sequence = sequence.upper()

    if not sequence:
        return False, "DNA sequence is empty"

    invalid_positions = []

    for index, base in enumerate(sequence):
        if base not in valid_bases:
            invalid_positions.append(index)

    if invalid_positions:
        return False, f"Invalid bases found at positions: {invalid_positions}"

    return True, "DNA sequence is valid"


# Sample DNA sequence
dna_sequence = "ATCGATCG"

is_valid, message = validate_dna(dna_sequence)

print("DNA Sequence:", dna_sequence)
print("Validation:", message)
