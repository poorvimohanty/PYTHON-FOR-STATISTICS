# Complete Descriptive Statistics Summary using NumPy
# Python for Statistics

import numpy as np

# Dataset
data = np.array([10, 20, 20, 30, 40, 40, 40, 50])

# 1. Central Tendency
mean = np.mean(data)
median = np.median(data)

# 2. Minimum, Maximum and Range
minimum = np.min(data)
maximum = np.max(data)
range_value = maximum - minimum

# 3. Variance and Standard Deviation
variance = np.var(data)
standard_deviation = np.std(data)

# 4. Quartiles and IQR
q1 = np.percentile(data, 25)
q3 = np.percentile(data, 75)
iqr = q3 - q1

# 5. Mean Deviation about Mean
mean_deviation = np.mean(np.abs(data - mean))

# 6. Central Moments
deviations = data - mean
mu2 = np.mean(deviations ** 2)
mu3 = np.mean(deviations ** 3)
mu4 = np.mean(deviations ** 4)

# 7. Skewness and Kurtosis
skewness = mu3 / (mu2 ** 1.5)
kurtosis = mu4 / (mu2 ** 2)
excess_kurtosis = kurtosis - 3

# 8. Display Complete Summary
print("DESCRIPTIVE STATISTICS SUMMARY")
print("--------------------------------")
print("Dataset:", data)
print("Number of Observations:", len(data))
print("Mean:", mean)
print("Median:", median)
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Range:", range_value)
print("Variance:", variance)
print("Standard Deviation:", standard_deviation)
print("First Quartile (Q1):", q1)
print("Third Quartile (Q3):", q3)
print("Interquartile Range:", iqr)
print("Mean Deviation:", mean_deviation)
print("Skewness:", skewness)
print("Coefficient of Kurtosis:", kurtosis)
print("Excess Kurtosis:", excess_kurtosis)

