# CENG111 - Question 08
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def m(n1,n2):
    for i in range(0,min(n1,n2)):
        j=min(n1,n2)-i
        if n1%j==n2%j==0:
            return j
        
print(m(192,72))

# A) 72
# B) 24
# C) 12
# D) 1
# E) None of these
