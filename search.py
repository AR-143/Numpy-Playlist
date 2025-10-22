import numpy as np

#Search
np1 = np.array([1,3,7,2,9,5,4])

x = np.where(np1==7)
print(np1)
print(x[0])
print(np1[x[0]])

#Return even items
y = np.where(np1 % 2 == 0)
print(y[0])

#Return odd items
z = np.where(np1 % 2 == 1)
print(z[0])