# CENG111 - Question 14
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def check(n):
    if n==1:
        return 1
    elif n==0:
        return 0
    else:
        return check(n-2)

print(map(check,[1,2,22,56,71,94,0,305]))

# A) [1, 0, 0, 0, 1, 0, 0, 1]
# B) [0, 1, 1, 1, 0, 1, 1, 0]
# C) [False, True, True, True, False, True, True, False]
# D) [True, False, False, False, True, False, False, True]
# E) None of these
