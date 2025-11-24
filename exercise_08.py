import numpy as np

np.random.seed(42)
matrix = np.random.randint(1, 10, size=(3, 3))
print(f"Matrix:\n{matrix}")

try:
    inverse_matrix = np.linalg.inv(matrix)
    print(f"Ma trận nghịch đảo:\n{inverse_matrix}")
except np.linalg.LinAlgError:
    print("Ma trận không có nghịch đảo")

eigenvalues, eigenvectors = np.linalg.eig(matrix)
print(f"Giá trị riêng của ma trận: {eigenvalues}")
print(f"Véc tơ riêng của ma trận:\n{eigenvectors}")
