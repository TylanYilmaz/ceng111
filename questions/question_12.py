# CENG111 - Question 12
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

a=4
b=6
c=25

def zapdos(a,b):
    def articuno(b,c):
        b=10
        print(b,c,end=" ")
        def moltres(c,d):
            c+=4
            print(b,c,end=" ")
        moltres(b,c)
    articuno(b,c)

def lugia(a,b):
    print(a,b,end=" ")
    zapdos(a,b)
    print(b,a)

lugia(a+b,b)

# A) 10 6 10 25 10 14 10 6
# B) 10 6 10 25 10 14 6 10
# C) 10 6 10 6 10 29 10 6
# D) 4 6 6 6 10 29 10 6
# E) None of these
