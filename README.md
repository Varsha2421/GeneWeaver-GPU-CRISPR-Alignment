# 🧬 GeneWeaver
### GPU-Accelerated CRISPR Alignment Engine

# GeneWeaver – GPU-Accelerated CRISPR Alignment Engine

## Project Overview
GeneWeaver is a GPU-accelerated DNA sequence alignment engine designed to identify matching DNA sequences efficiently using parallel computing.

The project explores CPU-based sequence processing and GPU acceleration using Python, NumPy, and Numba CUDA.

## Objectives
- Load and process DNA sequences in FASTA format.
- Divide genome sequences into smaller chunks.
- Perform DNA sequence matching.
- Detect mismatches and potential off-target sequences.
- Use GPU parallel processing to accelerate sequence comparison.
- Compare CPU and GPU performance.

## Technologies Used
- Python
- NumPy
- BioPython
- Numba
- CUDA
- Git and GitHub

## Project Structure

```text
GeneWeaver/
│
├── README.md
├── main.py
├── sample.fasta
├── data_loader.py
├── genome_parser.py
├── chunking.py
├── alignment.py
├── off_target.py
├── benchmark.py
├── sequence_array.py
├── gpu_info.py
├── gpu_alignment.py
├── gpu_data_transfer.py
└── gpu_matcher.py
```

## Week 1 – CPU-Based DNA Processing

- Project initialization and setup.
- Created sample FASTA dataset.
- Implemented DNA data loading.
- Parsed genome sequences.
- Divided DNA sequences into chunks.
- Implemented basic sequence matching.
- Developed mismatch detection.
- Started CPU performance benchmarking.

## Week 2 – GPU Acceleration

- Converted DNA sequences into NumPy arrays.
- Checked GPU availability using Numba CUDA.
- Developed an initial GPU alignment kernel.
- Implemented DNA data transfer to GPU memory.
- Developed GPU-based sequence comparison.
- Explored parallel processing using CUDA.

## Current Progress

GeneWeaver has progressed from basic DNA sequence processing toward GPU-based sequence alignment. Further work will focus on performance benchmarking, optimization, and distributed processing.

## Future Enhancements

- CPU vs GPU performance comparison.
- CUDA kernel optimization.
- Distributed genome processing using Dask.
- Alignment scoring and ranking.
- Performance monitoring dashboard.

