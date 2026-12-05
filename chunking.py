# GeneWeaver - DNA Sequence Chunking

from genome_parser import parse_genome


def split_sequence(sequence, chunk_size=4):

    chunks = []

    for i in range(0, len(sequence), chunk_size):
        chunk = sequence[i:i + chunk_size]
        chunks.append(chunk)

    return chunks


def main():

    print("===== GeneWeaver DNA Chunking =====")

    sequences = parse_genome("sample.fasta")

    for sequence_id, sequence in sequences.items():

        print("\nSequence ID:", sequence_id)

        chunks = split_sequence(sequence, 4)

        print("DNA Chunks:", chunks)


if __name__ == "__main__":
    main()
