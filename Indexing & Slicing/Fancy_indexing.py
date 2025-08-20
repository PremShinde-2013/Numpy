"""
array[ind 1, ind 2, ind 3]  --> numtiple indexing 

put one index next which we want to retrive
"""

# index starts with 0

import numpy as np 

arr = np.array([1,2,3,4,5,6,7])

print(3,5,7)

arr2d = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print(arr2d[[0,2], [1,2]])   # [2 9]  (picks (0,1) and (2,2))
