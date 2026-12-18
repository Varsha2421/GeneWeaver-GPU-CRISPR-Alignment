
import time


def show_dashboard():
    dna_chunks = [
        "ATCGAT",
        "GCGCTA",
        "TTAGGC",
        "ATATCG",
        "CGATGC"
    ]

    total_chunks = len(dna_chunks)

    print("=" * 40)
    print("       GENEWEAVER DASHBOARD")
    print("=" * 40)

    for index, chunk in enumerate(dna_chunks, start=1):
        time.sleep(1)

        progress = (index / total_chunks) * 100

        print(f"\nProcessing Chunk {index}")
        print(f"DNA Sequence: {chunk}")
        print(f"Progress: {progress:.0f}%")

    print("\n" + "=" * 40)
    print("DNA PROCESSING COMPLETED!")
    print(f"Total Chunks Processed: {total_chunks}")
    print("=" * 40)


if __name__ == "__main__":
    show_dashboard()
