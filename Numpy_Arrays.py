import numpy as np

# creatimg an array with numpy:
# 1D Array:
A1D = np.array([1,2,3,4,5])
print(A1D)

# 2D Array
A2D = np.array([[1,2,3],[4,5,6],[7,8,9]])
print(A2D)

# impoting the numpy library,
import numpy as np
import array as arr
#creating an array with numpy:
# 1d aray:
a1d=np.array([1,2,3,4,5])
print(a1d)
#2d array:
a2d=np.array([[1,2,3],[4,5,6],[7,8,9]]) 
print(a2d)
# [
#   123
#  456
#   789
# ]
 #methods and operations in numpy arrays:
 # 1. basic array information methods:
a=np.array([1,2,3,4,5])
 # ndim: returns the number of dimensions of the array.
print(a.ndim)
print(a2d.ndim)
#shape: returns a tuple showing the sizes of the array in each dimensions(rows,columns, etc..) 
print(a2d.shape) 
#size: returns the total number of elements in the array.
print(a2d.size)
# dtype: returns the datatype of the elements in the arraay.
print(a2d.dtype) #= type


# 2.Creating an array with numpy:
# zeros: creates an array of 6 zeros
print(np.zeros(6))
# ones:creates an array of 6 ones
print(np.ones(6))

# arange:
print(np.arange(1,11,1))
print(np.arange(0,11,2))
print(np.arange(1,11,2))
# linspace:creates 3 numbers evenly spaced between 0 and 1
print(np.linspace(0,1,3))

# Mathematical OPerations:
A = np.array([1,2,3,4,5])
L = [1,2,3,4,5,6]
print(A+6)
print(A-3)
print(A*2)
print(A/2)
print(A//2)
print(A**2)
print(A%2)

# Aggregate Functions
A = np.array([1,2,3,4,5])
# sum():
print(np.sum(A))
#  mean():
print(np.mean(A))
# max():
print(np.max(A))
# min():
print(np.min(A))
# median():
print(np.median(A))
# std():
print(np.std(A))

# matrix operations
Mat1 = np.array([[1,2,3],[4,5,6],[7,8,9]])
Mat2 = np.array([[9,8,7],[6,5,4],[3,2,1]])
print(Mat1+Mat2)
print(Mat1**2)
print(Mat1*Mat2)
# dot():
print(np.dot(Mat1,Mat2))
# Transpose
print(np.transpose(Mat1))