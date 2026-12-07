# GeneWeaver - GPU Information and CUDA Check

import numpy as np

try:
    from numba import cuda

    def check_gpu():

        print("===== GeneWeaver GPU Information =====")

        if cuda.is_available():

            print("GPU Status: Available")

            device = cuda.get_current_device()

            print("GPU Name:", device.name)
            print("CUDA Support: Enabled")

        else:

            print("GPU Status: Not Available")
            print("CUDA Support: Not Enabled")

        print("\nGPU Check Completed!")

except ImportError:

    def check_gpu():
        print("Numba is not installed.")
        print("Install using: pip install numba")


if __name__ == "__main__":
    check_gpu()
