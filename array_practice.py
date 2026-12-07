import numpy as np
marks = np.array([75, 82, 65, 91, 88])

print(np.sum(marks))
print(np.mean(marks))
print(np.max(marks))
print(np.min(marks))
print(np.sort(marks))
print(marks[1:4])

# Add a single number

a = np.array([10, 20, 30])

print(a + 5)

# Broadcasting with two arrays
a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

b = np.array([1, 2, 3])

print(a + b)