# GeneWeaver - Unit Testing

import unittest


def encode_sequence(sequence):
    mapping = {
        "A": 0,
        "C": 1,
        "G": 2,
        "T": 3
    }

    return [mapping[base] for base in sequence.upper()]


def find_matches(genome, target):
    matches = []

    for i in range(len(genome) - len(target) + 1):
        if genome[i:i + len(target)] == target:
            matches.append(i)

    return matches


def split_sequence(sequence, chunk_size):
    return [
        sequence[i:i + chunk_size]
        for i in range(0, len(sequence), chunk_size)
    ]


class TestGeneWeaver(unittest.TestCase):

    def test_dna_encoding(self):
        self.assertEqual(
            encode_sequence("ACGT"),
            [0, 1, 2, 3]
        )

    def test_sequence_matching(self):
        self.assertEqual(
            find_matches("ATCGATCG", "ATCG"),
            [0, 4]
        )

    def test_no_match(self):
        self.assertEqual(
            find_matches("AAAA", "CG"),
            []
        )

    def test_sequence_chunking(self):
        self.assertEqual(
            split_sequence("ATCGAT", 2),
            ["AT", "CG", "AT"]
        )

    def test_invalid_dna(self):
        with self.assertRaises(KeyError):
            encode_sequence("ATGX")


if __name__ == "__main__":
    unittest.main()
