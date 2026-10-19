# CENG111 - Question 15
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

C=[[0]*2]*3
for i in range(len(C)):
    for j in range(len(C[0])):
        C[i][j]=(i+1)*(j+1)

print(C)

# A) [[1, 0], [1, 0], [1, 0]]
# B) [[2, 4], [3, 4], [3, 6]]
# C) [[1, 2], [2, 4], [3, 6]]
# D) [[3, 6], [3, 6], [3, 6]]
# E) None of these

# Try: What does this alternative list construction print?
# C=[]
# for i in range(3):
#     C+=[2*[0]]
# for i in range(len(C)):
#     for j in range(len(C[0])):
#         C[i][j]=(i+1)*(j+1)
#
# print(C)
