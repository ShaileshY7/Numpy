"""
np.split(arr,kitne part me) equalsplit
np.hsplit() horizontally split
np.vsplit() verticallysplit
"""

import numpy as np

arr=np.array([10,20,30,40,50,60])
print(np.split(arr,2))
print(np.hsplit(arr,2))
# print(np.vsplit(arr,2)) it works on 2d array