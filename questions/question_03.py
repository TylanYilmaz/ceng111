# CENG111 - Question 03
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def f(L):
    L[:]=2*L
    L[0][:]=L[1]
    return L

X=[[1,2,3],[4,5],[6,7]]
print(f(X))

# A) [[1, 2, 3], [4, 5],[6, 7], [1, 2, 3], [4, 5], [6, 7]]
# B) [[4, 5], [4, 5], [6, 7]]
# C) [[4, 5], [4, 5], [6, 7], [4, 5], [4, 5], [6, 7]]
# D) [[4, 5], [4, 5], [6, 7], [1, 2, 3], [4, 5], [6, 7]]
# E) None of these
