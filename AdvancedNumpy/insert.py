"""
syntax->np.insert(arr,indexd,value,axis)
arr-originalarray
index-kisindex par
vlaue-kya 
axis-0 ->insert row wise
axis-1 ->isert cil wise
"""

import numpy as np

arr=np.array([10,20,30,40,50,60])
print(arr)
new_arr=np.insert(arr,1,100,0)
print(new_arr)