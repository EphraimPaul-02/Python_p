# # Functions:
# # A function is a block of code that performs a specific task.
# # It allows us to group instructions together and reuse them whenever we needed.
# # Instead of writing the same code again and again, we just define a function once and call it whenever required.
# # Syntax:
# def function_name(parameters):
#     # function body cade
#     # # optional
# # function_name()
# # example:
#  def greet():
#     print("Hello World!")
#     print("Hello World!")

# # Calling a Function:
# # Calling a Function means telling python to run the code inside a function by using it's name followed by paranthesis().
# # If the function needs the input (paramter), We peovide values (argument) inside the paranthesis.
# # When we call a function, python jumps to the function, excutes it's code, and then comes back to continue the program.
# def greet(name,branch): # function name
#     print("Hello World!",name,branch) #
#     greet("Shiva","CSE-AI&ML") # calling a function

# def greet(name):
#     print("Hello",name)
# greet("Paul")    

    
    
# # name = input("Enter your name:")
# # print("Hello",name)

# # types of Functional arguments
# # A . Positional Arguments:
# def greet(name,rollNo):
#     print("hello",name,"your rollNo is",rollNo)
# greet("Paul","E8")

# #  B. Key word Arguments:
# def greet(rollNo,name):
#     print("Hello",name,"your rollNo is",rollNo)
#     greet(name = "Paul",rollNo="E8")
    
# # Default Arguments:
# def greet(name="student"):
#     print("hello",name)  
#     greet()
# greet(name="paul")


# D . Variable-Length Arguments:
# L= 10,20,30,40,50
def sum1(*List1):
    sum2 = 0
    for i in range(len(List1)):
        sum2 = sum2+List1[i]
        print(sum2)
        print(type(List1))
        sum1(10,20,30,40,50)
# 2.**kwargs:(keyword variable-length arguments)
# collects multiple key=value pair into a dictionary.
def details(**info):
    for i,j in info . items():
        print(i,":",j)
details(Name= "paul",RollNo="E8",Branch="CSM")   

# Scope of the variable
x = 10
def var1():
    y = 5
    print("inside var1 function",x,y)
var1()
def var2():
    print("inside var2 function",x,y) 
var2()

print("outside function",x,y)

# Lambda functions :
# normal function
def sqe(a):
    print(a*a)
sqe(5)
#  