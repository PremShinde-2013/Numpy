import numpy as np 


"""

#    ** inserting 


np.insert(arr,index,value,axis=None)

axis --> 0, row-wise
         1, column wise



#  *****  Deleting 

np.delete (arr,index,value,axis=None)

"""


arr  = np.arange(12)
arr_2d = np.array([[1,2],[3,4]])

# print(np.split(arr, 2))    # ---> np.split(arr,split number)

print(np.insert(arr,3,103))   # add 103 and 3rd index

print(np.insert(arr_2d,1,[5,6],axis=1))   # add 103 and 3rd index

# print(np.append(arr,[133,433]))  # append 133 ,433 and ending

# print(np.delete(arr,[1,3]))      # delete index 1 and 3 value
