import numpy as np

np.random.seed(42)
A = np.random.randint(1, 10, size=(3, 3))
print(f"A:\n{A}")

B = np.array([10, 20, 30])
print(f"B: {B}")

add_result = A + B
print(f"Kết quả phép cộng A + B:\n{add_result}")

C = np.array([[10, 20, 30]])
sub_result = A - C
print(f"Kết quả phép trừ A - C:\n{sub_result}")
