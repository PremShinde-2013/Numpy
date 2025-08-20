# return number of array type

import numpy as np

array_d = np.array([1,2,3] )
array_2d = np.array([[1,2,3],
                     [4,5,6],
                     [7,8.0898989,9]])
array_3d = np.array([[[1,2,3],
                     [4,5,6],
                     [7,8.9,9], [73,84,55]]])

print(array_d.dtype)
print(array_2d.dtype)
print(array_3d.dtype)

