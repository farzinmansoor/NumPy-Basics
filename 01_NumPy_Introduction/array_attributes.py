import numpy as np

# Creating a 2D NumPy array
marks = np.array([
    [80, 75, 90],
    [65, 70, 85],
    [95, 92, 88]
])

print("Original Array:")
print(marks)

# ----------------------------
# Array Attributes
# ----------------------------

print("\n1. Number of Dimensions (ndim)")
print(marks.ndim)

print("\n2. Shape of Array (shape)")
print(marks.shape)

print("\n3. Total Number of Elements (size)")
print(marks.size)

print("\n4. Data Type (dtype)")
print(marks.dtype)

# ----------------------------
# Indexing
# ----------------------------

print("\n----- Indexing -----")

print("First element:", marks[0][0])
print("Element at Row 1, Column 2:", marks[1][2])
print("Element at Row 2, Column 1:", marks[2][1])

# Negative Indexing
print("\n----- Negative Indexing -----")

print("Last element:", marks[-1][-1])
print("Second last element in last row:", marks[-1][-2])

# ----------------------------
# 1D Array Indexing and Slicing
# ----------------------------

numbers = np.array([65, 78, 82, 91, 56])

print("\n1D Array:")
print(numbers)

print("\nFirst element:", numbers[0])
print("Third element:", numbers[2])
print("Last element:", numbers[-1])

print("\nSlicing (1:4):")
print(numbers[1:4])

# ----------------------------
# 2D Array Slicing
# ----------------------------

print("\n2D Array Slicing")

print("Rows 0 to 1 and Columns 1 to 2:")
print(marks[0:2, 1:3])

print("\nFirst Two Rows:")
print(marks[0:2])

print("\nLast Two Rows:")
print(marks[1:3])

print("\nFirst Column:")
print(marks[:, 0])

print("\nSecond Column:")
print(marks[:, 1])

print("\nLast Column:")
print(marks[:, -1])