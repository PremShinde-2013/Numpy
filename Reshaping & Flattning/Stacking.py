import numpy as np 

arr1 = np.array([[1,2,3,4,5],[6,7,8,9,0]])
arr2 = np.array([[1,2,3,4,5],[6,7,8,9,0]])

print(np.vstack([arr1,arr2]))       #  stack one above another
print(np.hstack([arr1,arr2]))      #  stack in one line 

print(np.concatenate((arr1,arr2),axis=1))