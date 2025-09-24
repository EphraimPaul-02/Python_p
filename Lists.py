
# # x = ["10","20","30","40","50"] # integer values
# # fruits = ["apple","banana","mango"] #string values
# # list2 = [10.1,20.2,30.3,40.4,50.5] #float values
# # list3 = [True,False,True] #boolean values
# # list4 = [10,20.5,"hello",True,"flase"] # multiple data types
# # print(x)
# # print(fruits)
# # print(list2)
# # print(list3)
# # print(list4)
# # # indexing lists
# # x = ["10","20","30","40","50"] # integer values
# # print(x[0])
# # print(x[1])
# # print(x[2])
# # print(x[3])
# # print(x[4])
# # # by negative indexing
# # print(x[-1])
# # print(x[-2])
# # print(x[-3])
# # print(x[-4])
# # # Slicing in lists
# # # slicing is taking out of a part from the main list.
# # # slicing will extracts the part or sublist using [start idx : end idx]
# # # example:
# # slc1 = ["prabhas","balayya","pspk","bob","bhai"]
# # print(slc1[1:3])
# # print(slc1[1:4])
# # print(slc1[-3:])
# # #adding Elements in list:
# # #we can add new values to a list in different ways:
# # #1. Append:Adds a single value at the end of the list.
# # KalkiCast = ["Prabhas","Kamal h","Amitha Bhachan","Deepika P","SSR"]
# # print(KalkiCast)
# # KalkiCast.append("Deesha patani")
# # print(KalkiCast)
# # # 2.Insert: Adds a single value at the particular position using index
# # KalkiCast.insert(2,"Vijay D")
# # print(KalkiCast)
# # # 3.Extending : Adds a multiple values at once by combining the lists 
# # KalkiCast.extend(["Anudeep","Mrunal T","bujji"])
# # print(KalkiCast)
# # #add bhramanandham
# # KalkiCast.insert(5,"bhramanandham")
# # #Removing Elements in list
# # #Removing the items in the list in different ways
# # #1. remove(): Removes or deletes the first occurrence of the specific items
# # KalkiCast.remove("Mrunal T")
# # print(KalkiCast)
# # #2. pop(): deletes the items from list at the particular position
# # KalkiCast.pop(6)
# # print(KalkiCast)
# # #3. clear(): Deletes the all items from the list
# # KalkiCast.clear()
# # print(KalkiCast)

# # # Changing the Elements:Lists are mutable,we can change the values after creating the lists using index
# # #KalkiCast[1] = "Sandeep R V"
# # print(KalkiCast)
# # # Mathematical OPerators in lists
# # # 1. Concatenation: joins the two lists together in one list
# # a = [1,2]
# # b = [3,4]
# # c = a+b
# # print(c)
# # # 2. Repetition: Repeats the elements of a list multiple times
# # """
# # a = [1,2]
# # n = int(input("Enter the n value:"))
# # b = a*n
# # print(b)
# # """
# # #  Searchind or checking
# # # We can check if an elemrnt or item values exists ina list or not
# # # in operator:In operator is amembership operator which returns the true values 
# # # when exists in list
# # a = [2,4,6,8,10,12,14]
# # if 2 in a:
# #     print("yes items is present in the list")
# # # not in operator:
# # # It is a membership operator , which returns the true values if the elements is not exists in the list.
# # print(3 not in a) 
# # # index():which gi9ves the position of the first occurence of an element or value.
# # print(a.index(8))

# # # count(): Which gives the number of elements in the list
# # a = [2,4,6,8,10,12,14]
# # cnt = 0
# # print(a.count(8))
# # for a in range(10):
# #     if a == 8:
# #         cnt = cnt+1
# # print(cnt)        

# # # Sorting: sort()
# # # It arranges elements either in ascending order (small to large)
# # #  or descending order (large to small.)
# # st = [25,12,5,31,13,18,7,45,55,68]
# # # AO = 5,7,8,12,13,18,25,31,45,55,68
# # st.reverse()
# # reversed
# # #  it flips the list so the last element will becomes the first element







# # #  Copying the list:
# # # Copying creates a new list with the same elements , 
# # # so changes in the new list do not affect the original list.
# # Frnd1 = ["A","C","D","A","D","B","C","C","A","A"]  
# # Frnd2 = Frnd1.copy()
# # Frnd2[2] = "B"
# # print(Frnd2)

# # # Built- in Function with loops:
# # # Python Programming provides many ready-made functions to work with the items.
# # st = [25,12,5,31,13,18,7,45,8,55,68]
# # st.sort()
# # # len(): Returns the number of elements.
# # print(len(st))
# # # max():Returns the maximum element from the list.
# # print(max(st))
# # # min():Returns the minimum element from the list.
# # print(min(st))
# # # sum():Returns the total sum of all numeric elements.
# # print(sum(st))

# # a = "hello world to the python programming"
# # b = a.split()
# # print(b)
# # # Multiple values using input data to the list:
# # a = (map(int,input("enter the multiple values:").split())) #10 20 30 40 50 
# # a.sort()
# # print(a) # ['10','20','30','40','50']#integer values

# # b = input("enter the values:").split() # 10 20 30 40 50 
# # print(b) #['10','20','30','40','50'] # string values
# # #
# # #Traversing a list:
# # # Accessing the elements using a loop
# # # using for loop 
# # cars = ["thar","jaguar","Audi","bmw"]
# # # index   0
# # for car in cars:     
# # print("cars=",car)
# cars = ["thar","jaguar","Audi","bmw"]
# # index    0      1       2      3
# for i in range(0,4):
#     print("cars",i,cars[i])

# # Adding elements using for loop:

# # list = []
# # n= int(input())
# # for  i in range(0,n):
# #      a = input("enter the car name ")
# #      list.append(a)
# #      print(list)

# # give the input values to the lists from 0 to 10
# # list = []
# # n= int(input("enter number of list values:"))
# # for  i in range(0,n):
# #      list.append(i)
# #      print(list)

# # sum of list items = 10 20 30 40 50 without using sum () .
# list1 = [10,20,30,40,50]
# sum = 0
# for i in list1:
#      sum = sum + i
#      print(sum)

# # Convert ["p","y","t","h","o","n"]  to python
# list2 =["y","t","h","o","n"]
# x = "p"
# for i in list2:
#      x = x+i
#      print(x)

#  #Find the Maximum and Minimum number from list without using max() and min()
# list3 = [7,18,12,31,45,17,10,23,229,227]
# list3.sort()
# print(list3)
# print("Maximum of list3 :",list3[9])
# print("Minimum of list3 :",list3[0])
    
# # Find the maximum and minimum number from list without using max,min,sort
# list4= [7,18,12,31,45,17,10,23,229,227]
# max1 = list4[0] #229
# min1 = list4[0] #7
# for num in list4: #[52,7,18,12,31,45,17,10,23,229,227]
#      if num > max1:
#           max1 = num
#      if num < min1:
#           min1 = num
          

# print(max1)
# print(min1)

# # Searching for an element in a list
# fruits = ["apple","banana","kewi","grapes"]
# print("apple" in fruits) # memebership operator
# if "banana" in fruits:   # conditional statements
#      print("yes")
# # Searching for an element in a list 
# Names = ["Malla reddy sir","Revanth reddy","Modi sir","KCR Sir","Rahul Gandhi"]
# Searching_name = input("Enter the name to be found: ")  # modi # kcr
# found = False 
# for i in Names:
#     if Searching_name == i:
#         found = True

# if found:
#     print("Yes")
# else:
#     print("No")

# # count even and odd numbers
# numbers = [0,1,2,3,4,5,6,7,8,9,10]    
# evn_cnt = 0
# Odd_cnt = 0

# for i in range(len(numbers)):
#      if numbers[i]%2 == 0:
#           evn_cnt += 1
#      else:
#           Odd_cnt += 1
# print("Number of even numbers are:",evn_cnt)
# print("Number of odd numbers are:",Odd_cnt)      
# #
# #  Reversing a list without reverse 
# list1 = [7,10,12,17,18,23,31,45,227,229]  
# # ind =   0 1  2  3  4  5  6  7  8   9
# l = len(list1)
# r_list = [-56,-9,-8,-30,30,45,23,-19,72,-55,-18,7,0]
# for i in range(l-1,-1,-1):
#      r_list.append(list1[i])
# print(r_list)

# # Removing all negative numbers using loop
# numbers = [-56,-9,-8,-30,30,45,23,-19,72,-55,-18,7,0]
# positive_list = []
# for i in range(len(numbers)):
#      if numbers[i] > 0:
#           positive_list.append(numbers[i])
# print(positive_list)


# # Multiply each element in the list
# numbers = [56,9,2,8,30,30,45,23,19,72,55,18,7,0]
# m = int(input("Enter the number to be multiplied:"))
# After_multiplication = []
# for i in numbers:
#      After_multiplication.append(i*m)
# print(After_multiplication)     
     

# 1.Write a program to find the average of all numbers in a list
# 2.Count how many positive , negative and zero values are ina list
# 3.Remove duplicate elements from a list
# 4.Write a program to separate even and odd numbers into two new lists.
# 5.Take a list of names and print the longest time.
# 1 ans:
list = [1,2,3,4,5,6,7,8,9] 
sum = 0
a = len(list)
for i in list:
     sum = sum+i
x = print(sum)
print(sum//a)

# 2 ans:
list2 = [-56,-9,-8,-30,30,45,23,-19,72,-55,-18,7,0]
positive_list = []
for i in range(len(list2)):
        if list2[i] > 0:
           positive_list.append(list2[i])
print(len(positive_list))
negative_list = []
for i in range(len(list2)):
     if list2[i] <0:
          negative_list.append(list2[i])
print(len(negative_list))
zero_list = []
for i in range(len(list2)):
        if list2[i] == 0:
           zero_list.append(list2[i])
print(len(zero_list))

# 4 ans:
list3 = [18,45,47,63,69,80,21,227,22,7,9]
evn_list=[]
for i in range(len(list3)):
     if list3[i]%2==0:
          evn_list.append(list3[i])
print(evn_list)
odd_list=[]
for i in range(len(list3)):
     if list3[i]%2!=0:
          odd_list.append(list3[i])
print(odd_list)                  