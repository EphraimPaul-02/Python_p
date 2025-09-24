# unique values only: it automatically removes duplicate values
a = {1,2,3,3,2,1,1,1,2}
print(a)
# Empty set
s1 = {}
s2 = set()
print(s1)
print(type(s1))
print(s2)
print(type(s2))

# Accessing sets:
# We cannot directly acess an element using index but we can acess an element using loops.
A = {"Rajinikant","Snake King","Upendra"}
for role in A:
    print(role)

# Adding an element in sets
S = {12,18,20,25,34,29,25} 
S.add(25)
S.update([34,29])
print(S)

# Deleting the elements in a set
S = {12,18,20,25,34,29,25}
S.remove(20)
print(S)
S.discard(25)
print(S)
S = {12,18,20,25,34,29,25}
S.pop()
print(S)
# clear(): Removes the every element from the set.
S = {12,18,20,25,34,29,25}
S.clear()
print(S)

# Mathematical Operations in Set:
# Union "U"="|":
A = {1,2,3,}
B = {4,5,6}
print(A|B)

# Intersection "∩" = "&"
A = {1,2,3,}
B = {4,5,6,3}
print(A&B)

# Difference "-" = "-"
A = {1,2,3,4}
B = {3,4,5,6}
print(A-B)
print(B-A)

# Symmetric difference "Δ" = "^"
A = {1,2,3,4}
B = {3,4,5,6}
print(A ^ B)

# Mathematical operations using functions:
A = {1,2,3,4}
B = {3,4,5,6}
# Union 
print(A.union(B))
# Intersection
print(A.intersection(B))
# Difference
print(A.difference(B))
# Symmetric Difference
print(A.symmetric_difference(B))

# len()
S = {10,15,82,96,22}
print(len(S))
# max():
print(max(S))
# min():
print(min(S))
# sum():
print(sum(S))
# sort():
print(sorted(S))