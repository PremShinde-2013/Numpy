import numpy as np


arr = np.arange(1000000)

# Python loop (slow)
res1 = [x*2 for x in arr]

# NumPy vectorized (fast)
res2 = arr * 2



# vectorization fast 🏃‍➡️🏃‍➡️🏃‍➡️🏃‍➡️🏃‍➡️🏃‍♂️‍➡️

p1 = np.array([1,2,3])
p2 = np.array([4,5,6])

dist = np.sqrt(np.sum((p1 - p2)**2))
print(dist)
