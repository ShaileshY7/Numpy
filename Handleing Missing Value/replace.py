import numpy as np
ar=np.array([1,2,np.inf,4,5,-np.inf])
print(ar)

new_arr=np.nan_to_num(ar,posinf=1000,neginf=-1000)
print(new_arr)