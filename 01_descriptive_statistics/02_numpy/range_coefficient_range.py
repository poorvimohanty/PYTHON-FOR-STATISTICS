# Range and Coefficient of Range using NumPy
# Python for Statistics

import numpy as np

# Dataset
data = np.array([10, 20, 20, 30, 40, 40, 40, 50])

# 1. Find the Largest and Smallest Values
largest = np.max(data)
smallest = np.min(data)

# 2. Calculate Range
range_value = largest - smallest

# 3. Calculate Coefficient of Range
coefficient_of_range = (largest - smallest) / (largest + smallest)

# 4. Display Results
print("Dataset:", data)
print("Largest Value:", largest)
print("Smallest Value:", smallest)
print("Range:", range_value)
print("Coefficient of Range:", coefficient_of_range)
