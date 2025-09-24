A = {"name":"Ephraim Paul"}
print(A)

# Creating Dictionary:
# Normal Dictionary:
BioData = {
    "Name":"Ephraim Paul",
    "Roll.No":"E8",
    "Branch": "CSE AI&ML",
    "Place":"Karimnagar"
}
# Dictionary using Constructor:
BioData1 = dict( Name="Ephraim Paul",RollNo="E8",
Branch= "CSE AI&ML", Place="Karimnagar")

# Empty dictinory:
E_D = {}

#  accesing elements in dictionary
BioData = {
    "Name":"Ephraim Paul",
    "Roll.No":"E8",
    "Branch": "CSE AI&ML",
    "Place":"Karimnagar"
}
#  square brackets []
print(BioData["Name"])
print(BioData["Roll.No"])
print(BioData["Branch"])
print(BioData["Place"])
#print(BioData["age"]) key error(because the age is not created in dictionary)

# Using get() method:
print(BioData.get("Name"))
print(BioData.get("Roll.No"))
print(BioData.get("Branch"))
print(BioData.get("Place"))
print(BioData.get("age")) # none instead of error


BioData = {
    "Name":"Ephraim Paul",
    "Roll.No":"E8",
    "Branch": "CSE AI&ML",
    "Place":"Karimnagar"
}

BioData["age"] = 19 # adding new key-values
print(BioData)
BioData["Place"] = "Dharmaram" # changing or updating the exsisted key-value 
print(BioData)

#Removing in Dictionary:

BioData = {
    "Name":"Ephraim Paul",
    "Roll.No":"E8",
    "Branch": "CSE AI&ML",
    "Place":"Karimnagar",
    "Role": "student",
}    
# pop():removes the key value
BioData.popitem()
print(BioData)
# del(delete):deletes the key from ditionary.
del BioData["Branch"]
print(BioData)
# clear():Removes every item from the dictionary.
BioData.clear()
print(BioData)

#  Dictionary methods:
# Methods allow you to access dictionary data easily
# keys(),values(),items(),
BioData = {
    "Name":"Ephraim Paul",
    "Roll.No":"E8",
    "Branch": "CSE AI&ML",
    "Place":"Karimnagar",
    "Role": "student",
}
# keys():it only prints the keys of the dictionary
print(BioData.keys())
# values(): it prints only the values of dictionary
print(BioData.values())
# items():it only prints the keys and values of dictionary
print(BioData.items())


# updating update(): update the multiple values
BioData.update({"Role":"Web Development","Place":"Hyderabad"})
print(BioData)

# Loops for Dictionary:
L = [10,20,30,40,50]
    
for i in range(0,5):
    print(L[i])

for i in L:
    print(i)    

BioData = {
    "Name":"Ephraim Paul",
    "Roll.No":"E8",
    "Branch": "CSE AI&ML",
    "Place":"Karimnagar",
    "Role": "student",
}
for i in BioData:
    print(i)
for i in BioData.items():
    print(i) 
for i in BioData.keys():
    print(i)  

# Nested Tuple:
T = (10,(20,30),(40,50) )
#i =(0      1      2 )
print(T[2])
print(T[2][1])

# Nested Dictionary:

Students = {
    "S1":{"Name":"Paul","RollNO":"E8"},
    "S2":{"Name":"shiva","RollNO":"E7"},
}
print(Students["S1"]["Name"])
print(Students["S2"]["RollNO"])
print(Students["S1"]["RollNO"])
print(Students["S2"]["Name"])