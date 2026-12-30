# Skewness using NumPy
# Python for Statistics

import numpy as np

# Dataset
data = np.array([10, 20, 20, 30, 40, 40, 40, 50])

# 1. Calculate Mean
mean = np.mean(data)

# 2. Calculate Deviations from Mean
deviations = data - mean

# 3. Calculate Second and Third Central Moments
mu2 = np.mean(deviations ** 2)
mu3 = np.mean(deviations ** 3)

# 4. Calculate Skewness
skewness = mu3 / (mu2 ** 1.5)

# 5. Display Results
print("Dataset:", data)
print("Mean:", mean)
print("Second Central Moment:", mu2)
print("Third Central Moment:", mu3)
print("Skewness:", skewness)
