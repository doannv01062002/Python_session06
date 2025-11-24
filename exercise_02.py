import numpy as np

arr1 = np.arange(1, 11)
print(f"arr1 = {arr1}")

arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"arr2 = \n{arr2}")

first_elem = arr1[0]
last_elem = arr1[-1]
middle_elem = arr1[5]

print(f"first_elem = {first_elem}")
print(f"last_elem = {last_elem}")
print(f"middle_elem = {middle_elem}")

sliced_arr = arr1[2:5]
print(f"sliced_arr = {sliced_arr}")

row2 = arr2[1, :]
col3 = arr2[:, 2]

print(f"row2 = {row2}")
print(f"col3 = {col3}")
