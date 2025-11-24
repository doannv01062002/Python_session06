import numpy as np

np.random.seed(42)
arr = np.random.randint(1, 10, size=(4, 4))
print(f"Array:\n{arr}")

sum_col = np.sum(arr, axis=0)
mean_col = np.mean(arr, axis=0)
std_col = np.std(arr, axis=0)

print(f"Tổng theo cột (axis=0): {sum_col}")
print(f"Trung bình theo cột (axis=0): {mean_col}")
print(f"Độ lệch chuẩn theo cột (axis=0): {std_col}")

sum_row = np.sum(arr, axis=1)
mean_row = np.mean(arr, axis=1)
std_row = np.std(arr, axis=1)

print(f"Tổng theo hàng (axis=1): {sum_row}")
print(f"Trung bình theo hàng (axis=1): {mean_row}")
print(f"Độ lệch chuẩn theo hàng (axis=1): {std_row}")
