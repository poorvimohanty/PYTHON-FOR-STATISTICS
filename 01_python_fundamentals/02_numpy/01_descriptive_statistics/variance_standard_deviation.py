# Variance and Standard Deviation using NumPy

import numpy as np

# Dataset
data = np.array([5, 10, 10, 20, 15])

# 1. Calculate Mean 
mean = np.mean(data)

# 2. Calculate Population Variance 
variance = np.var(data)

# 3. Calculate Population Standard Deviation
standard_deviation = np.std(data)

# 4. Calculate Sample Variance 
sample_variance = np.var(data, ddof=1)

# 5. Calculate Sample Standard Deviation 
sample_standard_deviation = np.std(data, ddof=1)

# Display Results
print("Dataset:", data)
print("Mean:", mean)
print("Population Variance:", variance)
print("Population Standard Variance:", standard_deviation)
print("Sample Variance:", sample_variance)
print("Sample Standard Deviation:", sample_standard_deviation)