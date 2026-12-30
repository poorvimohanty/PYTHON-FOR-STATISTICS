# Outlier Detection using IQR Method
# Python for Statistics

import numpy as np

# Dataset
data = np.array([10, 12, 14, 15, 16, 18, 100])

# 1. Calculate Quartiles
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)

# 2. Calculate Interquartile Range
iqr = q3 - q1

# 3. Calculate Lower and Upper Boundaries
lower_bound = q1 - (1.5 * iqr)
upper_bound = q3 + (1.5 * iqr)

# 4. Identify Outliers
outliers = data[(data < lower_bound) | (data > upper_bound)]

# 5. Display Results
print("Dataset:", data)
print("Q1:", q1)
print("Q3:", q3)
print("IQR:", iqr)
print("Lower Boundary:", lower_bound)
print("Upper Boundary:", upper_bound)
print("Outliers:", outliers)
