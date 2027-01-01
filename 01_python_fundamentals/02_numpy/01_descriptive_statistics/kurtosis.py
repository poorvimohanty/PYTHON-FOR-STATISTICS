# Kurtosis using NumPy
# Python for Statistics

import numpy as np

# Dataset
data = np.array([10, 20, 20, 30, 40, 40, 40, 50])

# 1. Calculate Mean
mean = np.mean(data)

# 2. Calculate Deviations from Mean
deviations = data - mean

# 3. Calculate Second and Fourth Central Moments
mu2 = np.mean(deviations ** 2)
mu4 = np.mean(deviations ** 4)

# 4. Calculate Coefficient of Kurtosis
beta2 = mu4 / (mu2 ** 2)

# 5. Calculate Excess Kurtosis
excess_kurtosis = beta2 - 3

# 6. Display Results
print("Dataset:", data)
print("Second Central Moment:", mu2)
print("Fourth Central Moment:", mu4)
print("Coefficient of Kurtosis:", beta2)
print("Excess Kurtosis:", excess_kurtosis)
