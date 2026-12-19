
from sequence_validator import validate_dna
from distributed_chunks import divide_dna
from alignment_ranker import calculate_score


def test_dna_validation():
    valid, message = validate_dna("ATCGATCG")
    assert valid is True
    print("DNA validation: PASSED")


def test_dna_chunking():
    chunks = divide_dna("ATCGATCG", 4)
    assert chunks == ["ATCG", "ATCG"]
    print("DNA chunking: PASSED")


def test_alignment_scoring():
    score = calculate_score("ATCG", "ATCG")
    assert score == 8
    print("Alignment scoring: PASSED")


def run_tests():
    test_dna_validation()
    test_dna_chunking()
    test_alignment_scoring()

    print("\nAll integration tests passed!")


if __name__ == "__main__":
    run_tests()
