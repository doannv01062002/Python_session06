import numpy as np
import time

np.random.seed(42)
arr_2d = np.random.randint(1, 20, size=(5, 5))
print(f"Mảng 2D:\n{arr_2d}")

arr_1d = np.array([10, 20, 30, 40, 50])
print(f"Mảng 1D: {arr_1d}")

# Broadcasting
add_broadcasting = arr_2d + arr_1d
print(f"Kết quả cộng (broadcasting):\n{add_broadcasting}")

sub_broadcasting = arr_2d - arr_1d
print(f"Kết quả trừ (broadcasting):\n{sub_broadcasting}")

# Ufunc
sqrt_ufunc = np.sqrt(arr_2d)
print(f"Kết quả căn bậc hai (ufunc):\n{sqrt_ufunc}")

add_ufunc = np.add(arr_2d, 5)
print(f"Kết quả cộng 5 vào mảng (ufunc):\n{add_ufunc}")

# Compare speed
# Create larger arrays for meaningful time comparison
large_arr = np.random.randint(1, 100, size=(1000, 1000))
large_vec = np.random.randint(1, 100, size=1000)

start_time = time.time()
res_loop = np.zeros_like(large_arr)
for i in range(large_arr.shape[0]):
    for j in range(large_arr.shape[1]):
        res_loop[i, j] = large_arr[i, j] + large_vec[j]
end_time = time.time()
print(f"Thời gian thực thi vòng lặp thủ công: {end_time - start_time:.6f} giây")

start_time = time.time()
res_broadcasting = large_arr + large_vec
end_time = time.time()
print(f"Thời gian thực thi broadcasting: {end_time - start_time:.6f} giây")
