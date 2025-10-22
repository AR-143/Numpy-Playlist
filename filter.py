import numpy as np

#Filtering numpy array with booleanindex list
np1 = np.array([1,2,3,4,5,6,7,8,9,10])

x = [True, True, False,False,False,False,False,False,False,False]

print(np1)
print(np1[x])


filtered = []
for things in np1:
    if things % 2 == 0:
        filtered.append(True)
    else:
        filtered.append(False)

print(np1)
print(filtered)
print(np1[filtered])

#Shortcut!
filtered = np1 % 2 == 0
print(np1)
print(filtered)
print(np1[filtered])