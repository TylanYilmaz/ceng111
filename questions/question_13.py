# CENG111 - Question 13
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def travis(x):
    print("scott",end=" ")
    return 6*x

def future(y):
    print("pluto",end=" ")
    return y%20

def young(z):
    print("thug",end=" ")
    return z**2

print(travis(young(future(23))))

# A) pluto thug scott 54
# B) scott thug pluto 54
# C) 54 pluto thug scott
# D) 54 scott thug pluto
# E) pluto 54 thug scott
