# Quartiles, Percentiles and IQR using NumPy 

import numpy as np 

# Dataset 
data = np.array([10, 20, 20, 30, 40, 40, 40, 50])

# 1. Sort the dataset
sorted_data = np.sort(data)

#2. Calculate Quartiles 
q1 = np.percentile(data, 25)
q2 = np.percentile(data, 50)
q3 = np.percentile(data, 75)

# 3. Calculate Interquartile Range 
iqr = q3 - q1 

# 4. Calculate Selected Percentiles 
percentiles = np.percentile(data, [10, 25, 50, 75, 90])

# Display Results 
print("Original Dataset:", data)
print("Sorted Dataset:", sorted_data)

print("First Quartile(Q1):", q1)
print("Second Quartile(Q2)", q2)
print("Third Quartile(Q3)", q3)

print("Interquartile Range:", iqr)

print("Selected Percentiles:", percentiles)