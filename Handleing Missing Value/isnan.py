"""
syntax=np.isnan(arr)
"""
import numpy as np

arr=np.array([1,2,np.nan,4,np.nan,5,np.nan])
print(np.isnan(arr))


# we not compare directly
print(np.nan==np.nan)