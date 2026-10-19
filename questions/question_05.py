# CENG111 - Question 05
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def g(L):
    if not L:
        return []
    if type(L[0])!=list:
        return g(L[1:]) if L[0] in g(L[1:]) else [L[0]]+g(L[1:])
    else:
        return g(L[0]+L[1:])

L = [
    "yasin",
    1,
    [True, False],
    2,
    [
        19,
        [2],
        "taylan",
        [
            42,
            [[4, 4, 5, "yasin", 999]],
            2,
        ],
        3,
    ],
    4,
    False,
]
print(g(L))

# A) ['yasin', 1, True, False, 2, 19, 'taylan', 42, 4, 5, 999, 3]
# B) [1, True, 19, 'taylan', 42, 5, 'yasin', 999, 2, 3, 4, False]
# C) ['yasin', 1, False, 2, 19, 'taylan', 42, 4, 5, 999, 3]
# D) [True, 19, 'taylan', 42, 5, 'yasin', 999, 2, 3, 4, False]
# E) Index Error
