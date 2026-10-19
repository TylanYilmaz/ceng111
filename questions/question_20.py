# CENG111 - Question 20
# Questions by Taylan Yılmaz (2025).
# Which one of the following statements is correct?

def fff(n):
    if n<=1:
        return 2
    else:
        return fff(n-1)*fff(n-2)

# Runner examples for the statement question above.
if __name__ == "__main__":
    print("fff(-2) =", fff(-2))
    print("fff(4.7) =", fff(4.7))

# A) The function will enter an infinite loop for n=-2.
# B) fff(4.7) will return 32.
# C) An iterative implementation of the same function will have to use the stack abstract data-type.
# D) A more efficient recursive version can be implemented to prevent recalculating the same values.
# E) None of these
