
# Measures of Central Tendency
# Mean, Median and Mode

data = [10, 20, 20, 30, 40, 40, 40, 50]

# 1. Calculate Mean
def calculate_mean(data):
    return sum(data) / len(data)


# 2. Calculate Median
def calculate_median(data):
    sorted_data = sorted(data)
    n = len(sorted_data)

    if n % 2 == 0:
        return (sorted_data[n//2 - 1] + sorted_data[n//2]) / 2
    else:
        return sorted_data[n//2]


# 3. Calculate Mode
def calculate_mode(data):
    frequencies = {}

    for value in data:
        frequencies[value] = frequencies.get(value, 0) + 1

    highest_frequency = max(frequencies.values())

    modes = [
        value for value, frequency in frequencies.items()
        if frequency == highest_frequency
    ]

    if highest_frequency == 1:
        return "No unique mode"

    return modes


# Display Results
print("Dataset:", data)
print("Mean:", calculate_mean(data))
print("Median:", calculate_median(data))
print("Mode:", calculate_mode(data))
