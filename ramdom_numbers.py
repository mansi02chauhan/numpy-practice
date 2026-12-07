import numpy as np

rng = np.random.default_rng()

# Generate a random integer
print(rng.integers(1, 101))

# Generate multiple random numbers
print(rng.integers(1, 101, size=5))

# Generate a 2D array of random numbers
print(rng.integers(1, 10, size=(2, 3)))

# Generate random decimal numbers
print(rng.random(5))

# Ramdom Choice 
students = np.array([
    "Raj", "Amit", "Neha", "Priya"
])

print(rng.choice(students))

# Shuffle an array
a = np.array([1, 2, 3, 4, 5])

rng.shuffle(a)

print(a)

# Random seed
rng = np.random.default_rng(42)

print(rng.integers(1, 101, size=5))