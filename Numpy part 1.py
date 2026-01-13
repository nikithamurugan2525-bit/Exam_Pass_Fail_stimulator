import numpy as np
x = np.array([1,2,3,4,5])
print(x)

#0 - dimension

a = np.array(25)
print("0 D array :\n")
print(a)

# 1 - Dimension array
b = np.array([2,4,6,8,10])
print("1 D array:\n")
print(b)

# 2-Dimension array
c = np.array([[1,2,3,4],[5,6,7,8]])
print("2 D array:\n")
print("\n",c)

# 3-Dimension array
d = np.array([[[1,2,3],[2,4,6]],[[5,6,7],[8,10,12]]])
print("3 D array:\n")
print("\n",d)

print(b.ndim) # checking the dimension through the built in function
print(a.ndim)
print(c.ndim)
print(d.ndim)

arr = np.array([1,2,3,4],ndmin=5)
print(arr)
print(arr.ndim)

print(x[2]) # accessing the array element through indexing
print(x[2] + x[3])

# accessing the 2 D array :

print(c[0,1])
print(d[0,1,2])

# slicing
print(c[1:4])
print(d[:3])
print(c[-4:-1])

print("\n",d[1,1,1])

### Data types :
#  i - integer
#  b - boolean
#  u - unsigned integer
#  f - float
#  c - complex float
#  m - timedelta
#  M - datetime
#  O - object
#  S - string
#  U - unicode string
#  V - fixed chunk of memory for other type ( void )

import numpy as np
arr = np.array([11,12,13,14,15])
print(type(arr))
print(arr.dtype) # dtype  is used to know the datatype of the element

# creating the data type with defined data type
import numpy as np
var = np.array([100,200,300,400,500],dtype='S')
print(var.dtype) # used to change the dtype of the array elements

# converting the array of elements into another data type
import numpy as np
arr = np.array([1.1,0.0,1.3,1.4,1.5])
new_arr = arr.astype('i') # we can use the word 'i' and also 'int'
print(arr)
print(new_arr)

new_arr1 = arr.astype(bool) # changing the data type into boolean
print(new_arr1)

# copy vs view

import numpy as np
array = np.array([111,112,113,114,115])
x = array.copy() # the copy will not affect the original array the modification is done only on the original array not implemented on the copied array
array[0] = 1111
print(x)
print(array)

# using view()

array[1] = 10
y = array.view()  # used to modify the both the array
print(y)
print(array)
 # checking array owns its data using base
print(x.base)
print(y.base)