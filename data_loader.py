# GeneWeaver - DNA Data Loader

def load_fasta(file_path):

    sequences = {}

    with open(file_path, "r") as file:

        sequence_id = None
        dna_sequence = ""

        for line in file:

            line = line.strip()

            if line.startswith(">"):

                if sequence_id is not None:
                    sequences[sequence_id] = dna_sequence

                sequence_id = line[1:]
                dna_sequence = ""

            else:
                dna_sequence += line

        if sequence_id is not None:
            sequences[sequence_id] = dna_sequence

    return sequences


if __name__ == "__main__":

    data = load_fasta("sample.fasta")

    for name, sequence in data.items():
        print("Sequence ID:", name)
        print("DNA:", sequence)
        print("Length:", len(sequence))
        print()
