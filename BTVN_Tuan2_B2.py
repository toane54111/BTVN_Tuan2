import numpy as np

a = np.array([[1, 5, 3],
              [7, 2, 9],
              [4, 8, 6]])

print("a.max()=", a.max())
print("a.max(0)=", a.max(0))
print("a.max(1)=", a.max(1))
