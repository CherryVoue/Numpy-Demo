"""
Python Version: 3.12.3
https://numpy.org/doc/stable/user/absolute_beginners.html

ndarray or N-dimensional array

array elements must be the same type
after creation, array size cannot change
2d array rows must be the same length
"""

import numpy as np

print("Create using list:")
test = np.array([1, 2, 3, 4, 5])
print(f"Array: {test}")
print()

print("Indexing:")
print(f"Index [0]: {test[0]}")
print(f"Index [3:]: {test[3:]}")
print()

print("Unlike lists, array slices reference the original object")
print(f"Original array: {test}")
temp = test[3:]
print(f"Sliced temp array [3:]: {temp}")
temp[0] = 6
print(f"Modify temp[0]=6: {temp}")
print(f"Original array: {test}")
print()
print()

test = np.array([[1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12]])
print("Attributes using 2d array (2x6):")
print(f"Array: {test}")
print()

print("Number of dimenstions: .ndim")
print(f"array.ndim: {test.ndim}")
print()

print("Number of elements along each dimension axis: .shape")
print(f"array.shape: {test.shape}")
print()

print("Number of elements in array: .size")
print(f"array.size: {test.size}")
print()

print("Data type of array: .dtype")
print(f"array.dtype: {test.dtype}")
