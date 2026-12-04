# GeneWeaver - Genomic FASTA Parser

from Bio import SeqIO


def parse_genome(file_path):

    print("===== GeneWeaver FASTA Parser =====")

    for record in SeqIO.parse(file_path, "fasta"):

        print("\nSequence ID:", record.id)
        print("DNA Sequence:", record.seq)
        print("Sequence Length:", len(record.seq))


if __name__ == "__main__":

    parse_genome("sample.fasta")

    print("\nFASTA parsing completed successfully!")
