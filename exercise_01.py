import numpy as np

arr1 = np.arange(1, 11)
print(f"arr1 = {arr1}")

print(f"shape1 = {arr1.shape}")
print(f"dtype1 = {arr1.dtype}")

arr1_float = arr1.astype(np.float32)
print(f"dtype_float = {arr1_float.dtype}")

arr2 = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(f"arr2 = \n{arr2}")

print(f"shape2 = {arr2.shape}")
print(f"dtype2 = {arr2.dtype}")
