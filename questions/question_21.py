# CENG111 - Question 21
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

def CreateStack(): return []
def Push(item, Stack): Stack.append(item)
def Pop(Stack): return Stack.pop()
def Top(Stack): return Stack[-1]
def IsEmptyStack(Stack): return Stack == []
def PA(op):
    '''Precedence and Associativity'''
    if op in ('+','-'):
        return (0,"left")
    if op in ('*','/'):
        return (1,"left")
    if op=="^":
        return (2,"right")
    
expr="((2+4)*(2^3^4-1))/2"
expr=list(expr)
S=CreateStack()
R=[]
for ch in expr:
    if ch.isdigit():
        R.append(ch)
    elif ch in "+-*/^":
        while (not IsEmptyStack(S) and Top(S) in "+-*/^" and 
               ((PA(ch)[1] == "left" and PA(ch)[0] <= PA(Top(S))[0]) or 
                (PA(ch)[1] == "right" and PA(ch)[0] < PA(Top(S))[0]))):
            R.append(Pop(S))
        Push(ch, S)
    if ch=="(":
        Push(ch,S)
    if ch==")":
        while Top(S)!="(":
            R.append(Pop(S))
        Pop(S)
else:
    while not IsEmptyStack(S):
        R.append(Pop(S))
print("".join(R))

# A) 24+234^^1-*2/
# B) 24+23^4^1-*2/
# C) 24+23^34^*-2/
# D) 24+234^1-^*2/
# E) 24+234^^1*-2/
