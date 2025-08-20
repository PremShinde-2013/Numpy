"""
array[index] --> 1d 
array[row,col] --> 2d 


retrive data based on condition 

"""

# index starts with 0

import numpy as np 

arr = np.array([1,2,3,4,5,6,7])

print(arr[arr>5])    #  --> retrive data which is greater than 5


