"""
array[index] --> 1d 
array[row,col] --> 2d 
"""

# index starts with 0

import numpy as np 

arr = np.array([1,2,3,4,5,6,7])

# print(arr[0])  #1st ele
# print(arr[2])  # 3d ele
# print(arr[-1])  # last ele


arr2d = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

print(arr2d[0, 1])   # 2 (row0,col1)
print(arr2d[1, :])   # [4 5 6] (entire row 1)
print(arr2d[:, 2])   # [3 6 9] (entire column 2)
