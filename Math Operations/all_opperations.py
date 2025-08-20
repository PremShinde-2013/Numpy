import numpy as np 

a = np.array([1,2,3])
b = np.array([4,5,6])

print(a*2)
print(a**2)
print(a + b)   # [5 7 9]
print(a * b)   # [4 10 18]
print(a - b)   # [-3 -3 -3]
print(a / b)   # [0.25 0.4 0.5]

print(np.sum(a))   # 6          # sum
print(np.mean(b))  # 5.0        # mean
print(np.std(b))   # 0.816        #  standard deviation
print(np.var(b))   # 0.6666       #  variance
