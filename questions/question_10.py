# CENG111 - Question 10
# Questions by Taylan Yılmaz (2025).
# What happens when the function call below is evaluated?

def datum(tree): return tree[0]
def left(tree): return tree[1]
def right(tree): return tree[2]
def isleaf(tree): return left(tree)==right(tree)==[]

def monkey_jump(tree):
    if isleaf(tree):
        return datum(tree)
    else:
        return monkey_jump(right(tree))

print(monkey_jump(
    [1,[8,[],[9,[],[]]],
       [2,[3,[],[]],[4,[],[5,[7,[],[]],[]]]]]))

# A) 1
# B) 2
# C) 7
# D) 9
# E) None of these
