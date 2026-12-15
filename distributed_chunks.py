
def divide_dna(sequence, chunk_size):
    chunks = []

    for i in range(0, len(sequence), chunk_size):
        chunk = sequence[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


# Sample DNA sequence
dna_sequence = "ATCGATCGGCTAACGTAGCT"

chunk_size = 5

chunks = divide_dna(dna_sequence, chunk_size)

print("Original DNA:", dna_sequence)
print("\nDivided DNA Chunks:")

for index, chunk in enumerate(chunks, start=1):
    print(f"Chunk {index}: {chunk}")
