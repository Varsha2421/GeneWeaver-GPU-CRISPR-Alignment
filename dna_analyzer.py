
def analyze_dna(sequence):
    sequence = sequence.upper()

    valid_bases = "ATCG"

    if not sequence:
        print("DNA sequence is empty.")
        return

    if any(base not in valid_bases for base in sequence):
        print("Invalid DNA sequence!")
        return

    total = len(sequence)

    a_count = sequence.count("A")
    t_count = sequence.count("T")
    c_count = sequence.count("C")
    g_count = sequence.count("G")

    gc_percentage = ((g_count + c_count) / total) * 100

    print("----- DNA ANALYSIS -----")
    print("DNA Sequence:", sequence)
    print("Total Bases:", total)
    print("A Count:", a_count)
    print("T Count:", t_count)
    print("C Count:", c_count)
    print("G Count:", g_count)
    print("GC Percentage:", round(gc_percentage, 2), "%")


dna = "ATCGATCGGCTA"

analyze_dna(dna)
