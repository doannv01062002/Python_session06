import numpy as np

np.random.seed(42)
arr = np.random.randint(1, 100, size=(3, 3))
print(f"Array:\n{arr}")

print(f"Min: {np.min(arr)}")
print(f"Max: {np.max(arr)}")
print(f"Sum: {np.sum(arr)}")
print(f"Mean: {np.mean(arr)}")
print(f"STD: {np.std(arr)}")

print(f"SumOfColumn: {np.sum(arr, axis=0)}")
print(f"MeanOfColumn: {np.mean(arr, axis=0)}")

print(f"SumOfRow: {np.sum(arr, axis=1)}")
print(f"MeanOfRow: {np.mean(arr, axis=1)}")
