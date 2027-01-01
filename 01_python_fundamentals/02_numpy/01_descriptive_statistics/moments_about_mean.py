# Moments about Mean using NumPy
# Python for Statistics

import numpy as np

# Dataset
data = np.array([10, 20, 20, 30, 40, 40, 40, 50])

# 1. Calculate Mean
mean = np.mean(data)

# 2. Calculate Deviations from Mean
deviations = data - mean

# 3. Calculate First Four Moments about Mean
first_moment = np.mean(deviations ** 1)
second_moment = np.mean(deviations ** 2)
third_moment = np.mean(deviations ** 3)
fourth_moment = np.mean(deviations ** 4)

# 4. Display Results
print("Dataset:", data)
print("Mean:", mean)
print("First Moment:", first_moment)
print("Second Moment:", second_moment)
print("Third Moment:", third_moment)
print("Fourth Moment:", fourth_moment)
