# with default values

# np.zeros(shape) --> (3) for 1d  --> (3,3) for 2d 

import numpy as np


#   for zero as default

default_value = np.zeros(3)


# for 1 as default

ones_array  = np.ones((3,3))


#  custom default
#  np.full((shape), value)

custome_array = np.full((2,3),7)

# print(default_value)
# print(ones_array)
print(custome_array)