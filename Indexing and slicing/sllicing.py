"""
arr[start:stop:step]
arr[start:stop] -1 to end-1
arr[::-1] reverse the array
"""
import numpy as np

arr=np.array([10,20,30,40,50,60])
print(arr[1:5])#print 1 to 4
print(arr[3:5])
print(arr[::2])#30 50
print(arr[::-1])# revese arrayprint(arr_2d)