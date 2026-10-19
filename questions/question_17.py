# CENG111 - Question 17
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

nums=[1,2.3,4,5.6,7.8,9.0,10,11.1,111]
for i in nums:
    if type(i)==float:
        nums.remove(i)
else:
    print(nums)

# A) [1, 4, 10, 111]
# B) [1, 4, 7.8, 10, 111]
# C) [1, 4, 9, 10, 111]
# D) [2.3, 5.6, 7.8, 9.0, 11.1]
# E) None of these
