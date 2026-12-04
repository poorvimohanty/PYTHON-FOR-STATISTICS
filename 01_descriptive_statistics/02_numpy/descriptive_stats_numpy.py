#Descriptive statistics using numpy 
#Mean, Median and Mode 

import numpy as np 

#Dataset
data = np.array([10, 20, 20, 30, 40, 40, 40, 50, ])

#1. Calculate Mean
mean = np.mean(data)

#2. Calculate Median
median = np.median(data)

#3. Calculate Mode
values, frequencies = np.unique(data, return_counts=True)

highest_frequency = np.max(frequencies)

modes = values [frequencies == highest_frequency]

if highest_frequency == 1: 
    mode = "No unique mode"
else:
    mode = modes 

    #Display Results 
    print("Dataset:", data)
    print("Mean", mean)
    print("Median", median)
    print("Mode", mode)