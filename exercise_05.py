import numpy as np
import time

np.random.seed(42)
arr = np.random.randint(1, 21, size=10)
print(f"Array: {arr}")

squared = arr ** 2
sqrt_val = np.sqrt(arr)

print(f"Squared: {squared}")
print(f"Sqrt: {sqrt_val}")

add_val = np.add(arr, 5)
mul_val = np.multiply(arr, 2)

print(f"Add 5: {add_val}")
print(f"Multiply by 2: {mul_val}")

arr_2d = np.random.randint(1, 100, size=(1000, 1000))

start_time = time.time()
res_loop = np.zeros_like(arr_2d)
for i in range(arr_2d.shape[0]):
    for j in range(arr_2d.shape[1]):
        res_loop[i, j] = arr_2d[i, j] + 5
end_time = time.time()
print(f"Thời gian thực thi vòng lặp thủ công: {end_time - start_time:.6f} giây")

start_time = time.time()
res_vec = arr_2d + 5
end_time = time.time()
print(f"Thời gian thực thi vectorization: {end_time - start_time:.6f} giây")
