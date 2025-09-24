# file = ("student.txt","r")
# content = file.read()
# print(content)
# file.close()
# Type of read():
# 1.read
# 2.readline()
# 3.readlines()


# 1.read
# file = open("student.txt","r")
# content = file.read()
# print(content)
# file.close()

#  2. readline() =>
# file = open("student.txt","r")
# content = file.readline() # 1st line
# content1 = file.readline() #2nd line
# content2 = file.readline() # 3rd line
# print(content)
# print(content1)
# print(content2)
# file.close()

#  3. readlines() =>
# file = open("student.txt","r")
# content = file.readlines()
# print(content)
# file.close()

# write,writelines
file = open("student.txt","w")
file.write("hello c++\n")
file.write("hello python\n")
lines = ["hello paul\n","hello shiva\n","hello Pra\n"]
file.writelines(lines)
file.close()

# append
file = open("student.txt","a")
file.write("hello c++\n")
file.close()