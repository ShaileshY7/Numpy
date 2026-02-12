"""
it is used to convert multi dimension array to 1 d array
ravel()->it modify the original array
flatten()-> it not modify the origiinal array
"""
import numpy as np

arr_2d=np.array([[1,2,3],[4,5,6]])
print(arr_2d.ravel())

print(arr_2d.flatten())