# try:
#     a = int(input("Enter the numerator: "))
#     b = int(input("Enter the denominator: "))
#     c = a/b
#     print(c)
# except ZeroDivisionError:
#     print("Error:Division by zero is is not possible")    
    
# try:
#     a = int(input("Enter the numerator: "))
#     b = int(input("Enter the denominator: "))
#     c = a%b
#     print(c)
# except ZeroDivisionError:
#     print("Error:Division by zero is is not possible")        

# try:
#     a = int(input("Enter the numerator: "))
#     b = int(input("Enter the denominator: "))
#     c = a//b
#     print(c)
# except ZeroDivisionError:
#     print("Error:Division by zero is is not possible") 
    
try:
    i = 3
    n = int(input("Enter the n value: "))    
    if i%n == 0:
        print("yes , number is multiple of ,n")
    else:
        print("No,number is not multiple of n")    
except ZeroDivisionError:
    print("Error:Division by zero is is not possible")   
    
# index error:
try:
    
    list = [10,20,30]
    print(list[5])
except:
    print("Error: the given index is not from the list")    
    
    
# key error
try:
    Dict = {"name":"paul","RollNo":"E8"} 
    print(Dict["age"])
except KeyError:
    print("Error:the given key is not from the list")
        
# type error
try:
    list = [10,20,30]
    sum = list+5
    print(sum)
except TypeError:
    print("Invalid type operation.")     
    
# NameError
try:
    print(Mult)
except NameError:
    print("Variable not declared")    