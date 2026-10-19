# CENG111 - Question 04
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def createNode(datum,left=[],right=[]):
    return [datum,left,right]

x=createNode(5)
y=createNode(6)
x[1].append(8)
print(x,"-",y)

# A) [5, [8], []] - [6, [], []]
# B) [5, [8], [8]] - [6, [], []]
# C) [5, [8], [8]] - [6, [8], [8]]
# D) [5, [8], []] - [6, [8], []]
# E) None of these

# Try: What does this alternative implementation print?
# def createNode(datum,left=None,right=None):
#     return [datum,left if left else [],right if right else []]
#
# x=createNode(5)
# y=createNode(6)
# x[1].append(8)
# print(x,"-",y)
