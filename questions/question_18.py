# CENG111 - Question 18
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?
#
# Assume repeated occurrences of the same integer or string literal
# refer to the same object.

p,r=13,"geralt"
q,s=13,"geralt"
l1,l2=[1,2,3],[1,2,3]
if id(p)==id(q):
    print("ciri",end=" ")
    if not id(l1)==id(l2) and id(r)==id(s):
        print("yennefer",end=" ")
        l1=l2
elif l1[0]==l2[0]:
    print("dandelion",end=" ")
    w=10/0
else:
    l1=l2+[999] 
if id(l1)==id(l2):
    print("regis",end=" ")
    l1=l2[:]
else:
    print("detlaff",end=" ")
print("henrietta",end=" ") if id(l1)==id(l2) else print("renfri",end=" ")
print("foltest") if id(l1[2])==id(l2[2]) else print("radovid")

# A) ciri yennefer regis renfri foltest
# B) ciri detlaff henrietta foltest
# C) ciri detlaff henrietta radovid
# D) dandelion regis henrietta foltest
# E) None of these

# Try: Find the Boolean values of the unexecuted parts of the code.
