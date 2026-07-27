import numpy as np

marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [95, 92, 88]
])

print("Original Array:")
print(marks)

print("Selected Rows and Columns:")
print(marks[0:2, 1:3])