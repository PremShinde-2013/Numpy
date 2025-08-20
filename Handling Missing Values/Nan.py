import numpy as np

"""
np.isnan(arr)  --> if ele is NOT A Number

np.isinf(arr)  --> T/F  is ele is infinity number

"""

arr = np.array([1,2,3,np.nan, 5,np.nan])

# print(np.isnan(arr))

# print(np.isinf(arr))   # [False False False False  True  True]


# clean = arr[~np.isnan(arr)]
# print(clean)   # [1. 2. 4.]


#  ***********************************         Replacing Missing Values      ********************

print(np.nan_to_num(arr, nan=100))
print(np.nan_to_num(arr, posinf=1000,neginf=-3000))

# # Replace NaN with column mean
# mean_val = np.nanmean(arr)
# print(np.where(np.isnan(arr), mean_val, arr))
