import numpy as np


#    ****************         Adding scalar to array 

# arr = np.array([1,2,3])
# print(arr + 10)       #  --->   [11 12 13]


#    ****************         Adding row vector to 2D array 


arr = np.array([[1,2,3],
                [4,5,6]])

vec = np.array([10,20,30])

print(arr + vec)  

# output 
# [[11 22 33]
#  [14 25 36]]


#    ****************         Column vector broadcasting

arr = np.array([[1,2,3],
                [4,5,6]])

col = np.array([[10],
                [20]])

print(arr + col)
# op             [[11 12 13]
#                [24 25 26]]
