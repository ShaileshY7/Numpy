"""
np.delete(arr,index,axis)
axis->0 row
axis->1 col
"""
import numpy as np
arr=np.array([[1,2,3],[4,5,6]])
new_arr=np.delete(arr,0,0)
print(new_arr)