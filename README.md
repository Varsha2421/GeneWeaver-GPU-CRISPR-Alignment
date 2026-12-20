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


## Project Overview
GeneWeaver is a Python-based project designed to analyze DNA sequences, identify matching regions, detect mismatches, and explore efficient sequence processing using GPU and distributed computing technologies.

## Objectives
- Process DNA sequences from input data.
- Identify matching DNA regions.
- Detect mismatches between sequences.
- Calculate and rank alignment scores.
- Explore GPU and distributed processing.

## Technologies Used
- Python
- NumPy
- BioPython
- Numba CUDA
- Dask
- Git and GitHub

## Project Modules
- main.py – Main project entry point.
- data_loader.py – Loads DNA input data.
- genome_parser.py – Parses FASTA sequences.
- chunking.py – Divides DNA sequences into chunks.
- alignment.py – Performs sequence matching.
- off_target.py – Detects mismatches.
- benchmark.py – Measures processing performance.
- sequence_validator.py – Validates DNA sequences.
- alignment_score.py – Calculates alignment scores.
- alignment_ranker.py – Ranks matching regions.
- distributed_chunks.py – Divides DNA data for processing.
- dask_processor.py – Processes chunks using Dask.
- gpu_optimizer.py – Optimizes sequence comparison using NumPy.
- dashboard.py – Displays processing progress.
- test_integration.py – Tests module integration.

## Working Process
1. Load DNA sequences.
2. Parse FASTA input.
3. Validate DNA bases.
4. Divide sequences into chunks.
5. Perform sequence matching.
6. Calculate and rank alignment scores.
7. Explore GPU and distributed processing.
8. Test and document the project.

## Future Enhancements
- Improve CUDA-based GPU acceleration.
- Process larger genome datasets.
- Improve alignment accuracy and performance.
- Develop a graphical dashboard.

## Conclusion
GeneWeaver demonstrates DNA sequence processing and alignment using Python. It provides a foundation for exploring efficient DNA analysis through parallel and distributed computing.


