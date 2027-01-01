# Indexing and Slicing NumPy Arrays
# Python for Statistics

import numpy as np

# 1. Create an Array
data = np.array([10, 20, 30, 40, 50, 60, 70])

# 2. Access Individual Elements
print("Original Array:", data)
print("First Element:", data[0])
print("Third Element:", data[2])
print("Last Element:", data[-1])

# 3. Perform Slicing
print("First Three Elements:", data[0:3])
print("Elements from Index 2 to 5:", data[2:6])
print("Elements from Index 3 Onwards:", data[3:])
print("Elements Before Index 4:", data[:4])
print("Every Second Element:", data[::2])

# 4. Indexing and Slicing in a 2D Array
matrix = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("\nTwo-Dimensional Array:\n", matrix)
print("Element at Row 1, Column 2:", matrix[0, 1])
print("First Row:", matrix[0, :])
print("Second Column:", matrix[:, 1])
