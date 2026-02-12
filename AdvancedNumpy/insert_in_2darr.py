import numpy as np

arr=np.array([[1,2],[3,4]])
new_arr=np.insert(arr,1,[5,6],0)#add in row wise
print(new_arr)
#   [1,2]
#   [5,6]
#   [3,4]
new_arr1=np.insert(arr,1,[5,6],1)#add col wise
print(new_arr1)
new_arr2=np.insert(arr,1,[5,6],None)#flatten
print(new_arr2)