"""
array[start : stop : step ]   

# stop-- exclude   -- write one step front where we want to stop

arr[start : end ]   --> start to end-1

negative step   -1  reverse

"""


import numpy as np 

arr = np.array([1,2,3,4,5,6,7])

print(arr[0:5])   #  stops at 4th index with is 5
print(arr[:4])    #  start with 0 end at 4rd index which is 4
print(arr[3:6])   #  start at 2nd index and ends at 5th index
print(arr[::-1])   #  reverse
