#  #  Area of Circle
# pi = 3.14 r = 7
# print(pi*r**2)
# # Area Of Traingle
# x = 0.5
# b = 12
# h = 15
# print(x*b*h)

# # AOT = 1/2*base*height
# height = int(input("Enter The Height Value:"))
# base = int(input("Enter the base value:"))
# AOT = 1/2*base*height
# print(AOT)
# # finding square and cube of a number
# x = int(input("Enter the value:"))
# s = print(x**2)
# c = print(x**3) 

# #km -> m, m -> cm,
# dis = 25
# find the number it is even or odd
#Even = 0,2,4,6,8,0 .....
#Odd = 1,3,5,7,9.....
# num = int(input("Enter the number: "))
# if num%2==0:
#     print("Number is Even")
# else:
#     print("Number is Odd") 

#  # Eligibility for Voting
# Age = int(input("Enter the Age: "))
# if Age >= 18:
#     print("Yes the person is eligible for voting") 
# else:
#     print("The Person is not eligible")    

# Leap year or not
"""
year = int(input("Enter the year: "))
if (year%4==0 and year%100!=0) or year%400==0:
    print("yes it is a leap year")
else:
    print("It's not a leap year.")
"""
x = ["apple","banana"]    
x.append("y")
print(x)
x.insert(1,"z")
print(x)
x.extend(["p","i","n"])
print(x)

x = "hi"
for i in range (101):
    print(x)