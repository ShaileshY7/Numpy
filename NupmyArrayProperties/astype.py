# it is used to convert one datatype to another datatype

import numpy as np

arr=np.array([1.2,3.5,6.7])
int_arr=arr.astype(int)

print(int_arr)
print(int_arr.dtype)