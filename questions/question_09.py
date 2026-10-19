# CENG111 - Question 09
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

k=list("kassandrrra")
for i in range(0,len(k)-1):
    if k[i]==k[i+1]:
        for j in range(i,len(k)-1):
            k[j]=k[j+1]

print(str(k))

# A) kasandrraaa
# B) ['k', 'a', 's', 'a', 'n', 'd', 'r', 'r', 'a', 'a', 'a']
# C) kasandraaaa
# D) ['k', 'a', 's', 'a', 'n', 'd', 'r', 'a', 'a', 'a', 'a']
# E) None of these
