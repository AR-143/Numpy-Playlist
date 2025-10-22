import numpy as np

#Slicing numpy array
np1 = np.array([1,2,3,4,5,6,7,8,9])

#2,3,4,5
print(np1[1:5])

#Return something till end given array
print(np1[3:])

#Return negative slice
print(np1[-3:-1])

#Steps
print(np1[1:5])#2-5

print(np1[1:5:2])#2-5 in steps of 2

#Steps on entire array
print(np1[::2])
print(np1[::3])

#Slice a 2-d array
np2 = np.array([[1,2,3,4,5],[6,7,8,9,10]])
#Pull out a single item
print(np2[1,2])

#Slice a 2-d array 2,3
print(np2[0:1, 1:3])

#Slice from both rows 2,3 and 7,8
print(np2[0:2, 1:3])