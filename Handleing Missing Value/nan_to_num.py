"""
syntax->np.nan_to_num(arr,nan) default-nan=0
"""
import numpy as np

arr=np.array([1,2,np.nan,4,np.nan,5,np.nan])

new_arr=np.nan_to_num(arr,nan=100)
print(new_arr)