# Mean Deviation using NumPy
# Python for Statistics

import numpy as np

# Dataset
data = np.array([10, 20, 20, 30, 40, 40, 40, 50])

# 1. Calculate Mean and Median
mean = np.mean(data)
median = np.median(data)

# 2. Calculate Absolute Deviations from Mean
deviations_mean = np.abs(data - mean)

# 3. Calculate Mean Deviation about Mean
md_mean = np.mean(deviations_mean)

# 4. Calculate Absolute Deviations from Median
deviations_median = np.abs(data - median)

# 5. Calculate Mean Deviation about Median
md_median = np.mean(deviations_median)

# 6. Display Results
print("Dataset:", data)
print("Mean:", mean)
print("Median:", median)
print("Mean Deviation about Mean:", md_mean)
print("Mean Deviation about Median:", md_median)
