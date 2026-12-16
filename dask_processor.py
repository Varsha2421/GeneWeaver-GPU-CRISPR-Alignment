
from dask import delayed, compute


def process_dna_chunk(chunk):
    gc_count = chunk.count("G") + chunk.count("C")
    total_bases = len(chunk)

    gc_percentage = (gc_count / total_bases) * 100 if total_bases else 0

    return {
        "chunk": chunk,
        "length": total_bases,
        "GC percentage": round(gc_percentage, 2)
    }


# Sample DNA chunks
dna_chunks = [
    "ATCGAT",
    "GCGCTA",
    "TTAGGC",
    "ATATCG"
]

# Create parallel tasks
tasks = [delayed(process_dna_chunk)(chunk) for chunk in dna_chunks]

# Execute tasks
results = compute(*tasks, scheduler="threads")

print("DNA Processing Results:")

for result in results:
    print(result)
