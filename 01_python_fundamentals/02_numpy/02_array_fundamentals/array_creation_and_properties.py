# Creating and Understanding NumPy Arrays
# Python for Statistics

import numpy as np

# 1. Create Arrays
one_dimensional = np.array([10, 20, 30, 40, 50])

two_dimensional = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

# 2. Display One-Dimensional Array Properties
print("ONE-DIMENSIONAL ARRAY")
print("Array:", one_dimensional)
print("Number of Dimensions:", one_dimensional.ndim)
print("Shape:", one_dimensional.shape)
print("Total Elements:", one_dimensional.size)
print("Data Type:", one_dimensional.dtype)

# 3. Display Two-Dimensional Array Properties
print("\nTWO-DIMENSIONAL ARRAY")
print("Array:\n", two_dimensional)
print("Number of Dimensions:", two_dimensional.ndim)
print("Shape:", two_dimensional.shape)
print("Total Elements:", two_dimensional.size)
print("Data Type:", two_dimensional.dtype)
