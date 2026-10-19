# CENG111 - Question 22
# Questions by Taylan Yılmaz (2025).
# Which one of the following statements is correct?

def CreateStack(): return []
def Push(item, Stack): Stack.append(item)
def Pop(Stack): return Stack.pop()
def Top(Stack): return Stack[-1]
def IsEmptyStack(Stack): return Stack == []

expr="24+223^^1-*2/"
S=CreateStack()
for ch in expr:
    if ch.isdigit():
        Push(ch,S)
    else:
        value_right=Pop(S)
        value_left=Pop(S)
        Push(eval(str(value_left)+ch+str(value_right)),S) if ch!="^" else \
            Push(int(value_left)**int(value_right),S)
else:
    print(Top(S))

# A) The above algorithm implemented in Python is called the 'Prefix Evaluation Algorithm'.
# B) The code would function the same if we removed the 'if ch!="^" else Push(int(value_left)**int(value_right),S)' part.
# C) The algorithm processes parentheses first, then evaluates the remaining operators.
# D) The code will print '189'.
# E) To get the input expression for the algorithm we have likely used Dijkstra's Shunting Yard Algorithm on an infix expression.
