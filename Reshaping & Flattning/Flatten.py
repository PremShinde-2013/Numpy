import numpy as np 

arr = np.arange(0,24,2)
reshap = arr.reshape(3,4)
print(reshap)

print(arr.flatten())   # ---> creates copy
print(arr.ravel())  # ---> gives view only  faster