My_tuple = ("x","y")
print(My_tuple)
print(type(My_tuple))

# Creating a empty tuple:
# Empty tuple
Et = ()
# tuple with numbers:
N = (1,2,3,4,5,6,7,8,)
# tuple with strings:
s = ("A","B","C","a","b","c")
# tuple with mixed datatypes
M = (24,3.14,"A","c",True,"false")
# tuple with single element:
a = 10 # Int
print(type(a))
b = [10] #list
print(type(b))
c = (10,) #tuple
print(type(c))


# Accesing Elements:
# Tuple uses index values to acess an element.
A = (10,20,30,40)
#i    0  1  2  3
print(A[0])
print(A[1])
print(A[2])
print(A[3])
print(A[-1])
print(A[-2])
print(A[-3])
print(A[-4])

# Slicing the tuple:
# extracts part of the tuple using start index and end index
# ([start index:  end index])
A = (10,20,30,40)
#i    0  1  2  3
print(A[:])
print(A[:2])
print(A[-1:-3])

# Changing the values:
# tuples are immtutable, so we cannot change the values.
# A[1] = 50
# print(A) typeerror:tuple object does not support items assignment
# append():
# A.append(50)
# print(A)  error

# Length:
print(len(A))
# max
print(max(A))
# min
print(min(A))
# sum
print(sum(A))
# Concatenation
a = ("apple","banana")
b = ("kewi","grapes")
print(a+b)
# Repetation
a = ("apple")
print(a*2)

# Searching and Checking:
a=('apple', 'banana', 'kewi', 'grapes')
print("apple" in a)
# using if statements
if "apple" in a:
    print("yes")
print("bus" not in a)    

#  index
print(a[1])
# count
print(a.count("apple"))
# sorting and reversing
# print(a.sort()) sorting will work on tuple and also reverse

# copying
# frnd1 = ('apple', 'banana', 'kewi', 'grapes')
# frnd2 = frnd1.copy()
# print(frnd2)  copy will work on tuple
s

# Nested Tuple:
T = (10,(20,30),(40,50) )
#i =(0      1      2 )
print(T[2])
print(T[2][1])