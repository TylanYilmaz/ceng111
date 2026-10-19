# CENG111 - Question 24
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

k=0
for i in range(4):
    if i==k+1:
        break
    for j in range(3):
        if i==j:
            continue
        for k in range(0,2):
            if j==k:
                break
print(i,j,k)

# A) 4 3 2
# B) 3 2 1
# C) 2 2 1
# D) 1 0 0
# E) None of these
