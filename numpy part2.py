# array shape
import numpy as np
array = np.array([[1,2,3,4,5,6,7],[2,4,6,8,10,12,14]])
print(array.shape) # the shape of array elements in rows and colummns

arr = np.array([1,2,3,4,5],ndmin=5)
print(arr)
print(arr.shape)

#reshaping the array
x = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
new_arr = x.reshape(2,6) #converting the 1D array into 2 D array
print(new_arr)

new = x.reshape(2,3,2) # converting the 1 D array into 2D array
print(new)
print(x.reshape(2,6).base)

arr1 = x.reshape(2,6,-1)
print(arr1) # the -1 is used as a unknown dimension

print(new_arr.reshape(-1)) # flattering the array into its own dimension
# iterating the array :

for x1 in arr:
    print(x1)

for x in new_arr:
    for y in x:
        print(y)



arr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print("iteration of 3D array")
for x in arr:
  for y in x:
    for z in y:
      print("\n",z)

for x in np.nditer(arr): #using the nditer()
    print(x)




arr = np.array([1, 2, 3])

for x in np.nditer(arr, flags=['buffered'], op_dtypes=['S']): # takes the blank space
  print(x)

#using the nditer()
arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

for x in np.nditer(arr[:, ::2]):
  print(x)


#using the ndenumerate()
arr = np.array([1, 2, 3])

for idx, x in np.ndenumerate(arr):
  print(idx, x)

x = np.array([10,20,30,40,50])
y = np.array([20,30,40,50,60])
arr = np.concatenate((x , y))
print(arr) # the concatenate process

a = np.array([[1,2,3],[4,5,6]])
b = np.array([[2,4,6],[3,6,9]])
arr1 =  np.concatenate((a,b),axis = 1)
print(arr1)

# using stack() to join the one dimensional data
a1 = np.array([10,20,30,40,50])    #which is used to join the elements by their index positions
a2 = np.array([11,12,13,14,15])
arr2 = np.stack((a1,a2),axis = 1)
print(arr2)

# using hstack() along the rows

a1 = np.array([10,20,30,40,50])    #which is used to join the elements by their index positions
a2 = np.array([11,12,13,14,15])
arr3 = np.hstack((a1,a2))
print(arr3)

# using the vstack() along the columns
a1 = np.array([10,20,30,40,50])    #which is used to join the elements by their index positions
a2 = np.array([11,12,13,14,15])
arr4 = np.vstack((a1,a2))
print(arr4)

# using the dstack() to stack along the  height

a1 = np.array([10,20,30,40,50])    #which is used to join the elements by their index positions
a2 = np.array([11,12,13,14,15])
arr5 = np.dstack((a1,a2))
print(arr3)

# spliting the arraay
arr = np.array([1, 2, 3, 4, 5, 6])

newarr = np.array_split(arr, 3)

print(newarr)
# searching the array of element

arr = np.array([1, 2, 3, 4, 5, 4, 4])
x = np.where(arr == 4) # which will give the index position of the number 4
print(x)

# filtering the array using the boolean
arr = np.array([41, 42, 43, 44])
x = [True, False, True, False]
newarr = arr[x]
print(newarr)
