import numpy as np

np1 = np.array([0,1,2,3,4,5,6,7,8,9])
print(np1)
print(np1.shape)

#Arange
np2 = np.arange(10)
print(np2)

#Step
np3 = np.arange(0,10,2)
print(np3)

#Zeros
np4 = np.zeros(10)
print(np4)

#Multi-dimensional zeros
np5 = np.zeros((2,10))
print(np5)

#Full
np6 = np.full((10),6)
print(np6)

#Multi-dimensional Full
np7 = np.full((2,10), 6)
print(np7)

#Convert a python list into numpy array
mylist = [1,2,3,4,5,6,7]
np8 = np.array(mylist)
print(np8)