import numpy as np
a = np.array([
    [1, 2],
    [3, 4]
])

print(np.linalg.det(a))

#Inverse of a matrix

a = np.array([
    [1, 2],
    [3, 4]
])

print(np.linalg.inv(a))

#Solving linear equations

a = np.array([
    [2, 1],
    [1, 1]
])

b = np.array([10, 6])

result = np.linalg.solve(a, b)

print(result)