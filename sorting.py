import numpy as np

#np.sort()
np1 = np.array([1,4,9,5,6,10,3,7,2,8])
print(np1)
print(np.sort(np1))

#alphabetical
np2 = np.array(["John","Ajay","Xion","Sam"])
print(np2)
print(np.sort(np2))

#Booleans
np3 = np.array(["False","True","True","False"])
print(np3)
print(np.sort(np3))

#Return a copy but not change
print(np1)
print(np.sort(np1))
print(np1)

#2-D array
np5 = np.array([[1,4,7,0],[2,5,3,6]])
print(np5)
print(np.sort(np5))