# Arrays in Python:
# Importing array module.
import array as arr

# Creating an array
Numbers = arr.array('i',[1,2,3,4,5])
print(type(Numbers))
print(Numbers)
# i = integer
# f = float
# u = String


# Accessing Array Elements.
print(Numbers[0])
print(Numbers[1])
print(Numbers[2])
print(Numbers[-1])
print(Numbers[-3])

# Adding An Element in array
Numbers.append(7)
print(Numbers)
Numbers.insert(2,6)
print(Numbers)
Numbers.extend([10,11])
print(Numbers)

# Removing or deleting
Numbers.remove(1)
print(Numbers)

# Updating an Element:
Numbers[0] = 13
print(Numbers)  # [13, 6, 3, 4, 5, 7, 10, 11]

# Looping through Arrays:
for i in Numbers:
    print(i)

#Basic operators in python 
# len()
# max()
# min()
# sum() 