# CENG111 - Question 06
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def A(m,n):
    if m==0:
        return n+1
    if m>0 and n==0:
        return A(m-1,1)
    if m>0 and n>0:
        return A(m-1,A(m,n-1))
    
print(A(2,1))

# A) 8
# B) 7
# C) 6
# D) 5
# E) 4

# Try: Evaluate A(3,1).
# print(A(3,1))
