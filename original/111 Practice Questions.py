#CENG111 Practice Questions
#Made by Taylan Yılmaz 2025

#Question 1
'''What is the output of the following code segment?'''
def taylor(lst):
    lst.append("west")
    lst=["anti","hero"]
    return lst
my_list=["kanye"]

print(my_list,end="/") 
print(taylor(my_list),end="/") 
print(my_list) 
'''
A)['kanye', 'west']/['anti', 'hero']/['kanye', 'west']
B)['kanye']/['anti', 'hero']/['kanye', 'west']
C)['kanye']/['anti', 'hero']/['anti', 'hero']
D)['kanye']/['kanye', 'west']/['kanye', 'west']
E)None of these
'''

#Question 2
'''What is the output of the following code segment?'''
def swift(lst):
    lst.append("west")
    lst=["anti","hero"]
    return lst
her_list=["kanye"]

print(her_list,swift(her_list)) 
'''
A)['kanye', 'west'] ['anti', 'hero']
B)['kanye'] ['anti', 'hero']
C)['kanye'] ['anti', 'hero', 'west']
D)['anti', 'hero'] ['anti', 'hero']
E)None of these
'''

#Question 3
'''What is the output of the following code segment?'''
def f(L):
    L[:]=2*L
    L[0][:]=L[1]
    return L

X=[[1,2,3],[4,5],[6,7]]
print(f(X))
'''
A)[[1, 2, 3], [4, 5],[6, 7], [1, 2, 3], [4, 5], [6, 7]]
B)[[4, 5], [4, 5], [6, 7]]
C)[[4, 5], [4, 5], [6, 7], [4, 5], [4, 5], [6, 7]]
D)[[4, 5], [4, 5], [6, 7], [1, 2, 3], [4, 5], [6, 7]]
E)None of these
'''

#Question 4
'''What is the output of the following code segment?'''
def createNode(datum,left=[],right=[]):
    return [datum,left,right]

x=createNode(5)
y=createNode(6)
x[1].append(8)
print(x,"-",y) 
'''
A)[5, [8], []] - [6, [], []]
B)[5, [8], [8]] - [6, [], []]
C)[5, [8], [8]] - [6, [8], [8]]
D)[5, [8], []] - [6, [8], []]
E)None of these
'''
#Try
'''def createNode(datum,left=None,right=None):
    return [datum,left if left else [],right if right else []]

x=createNode(5)
y=createNode(6)
x[1].append(8)
print(x,"-",y)'''

#Question 5
'''What is the output of the following code segment?'''
def g(L):
    if not L:
        return []
    if type(L[0])!=list:
        return g(L[1:]) if L[0] in g(L[1:]) else [L[0]]+g(L[1:])
    else:
        return g(L[0]+L[1:])

L=["yasin",1,[True,False],2,[19,[2],"taylan",[42,[[4,4,5,"yasin",999]],2,],3],4,False]
print(g(L)) 
'''
A)['yasin', 1, True, False, 2, 19, 'taylan', 42, 4, 5, 999, 3]
B)[1, True, 19, 'taylan', 42, 5, 'yasin', 999, 2, 3, 4, False]
C)['yasin', 1, False, 2, 19, 'taylan', 42, 4, 5, 999, 3]
D)[True, 19, 'taylan', 42, 5, 'yasin', 999, 2, 3, 4, False]
E)Index Error
'''

#Question 6
'''What is the output of the following code segment?'''
def A(m,n):
    if m==0:
        return n+1
    if m>0 and n==0:
        return A(m-1,1)
    if m>0 and n>0:
        return A(m-1,A(m,n-1))
    
print(A(2,1)) 
'''
A)8
B)7
C)6
D)5
E)4
'''
#Try A(3,1) if you are insane.

#Question 7
'''What is the output of the following code segment?'''
a=[1,2,3,4]
b=a 
a[0]=b
print(a[0][2],a)
'''
A)2 [b, 2, 3, 4]
B)3 [b, 2, 3, 4]
C)3 [[...], 2, 3, 4]
D)3 [[1, 2, 3, 4], 2, 3, 4]
E)Error
'''

#Question 8
'''What is the output of the following code segment?'''
def m(n1,n2):
    for i in range(0,min(n1,n2)):
        j=min(n1,n2)-i
        if n1%j==n2%j==0:
            return j
        
print(m(192,72)) 
'''
A)72
B)24
C)12
D)1
E)None of these
'''

#Question 9
'''What is the output of the following code segment?'''
k=list("kassandrrra")
for i in range(0,len(k)-1):
    if k[i]==k[i+1]:
        for j in range(i,len(k)-1):
            k[j]=k[j+1]

print(str(k)) 
'''
A)kasandrraaa
B)['k', 'a', 's', 'a', 'n', 'd', 'r', 'r', 'a', 'a', 'a']
C)kasandraaaa
D)['k', 'a', 's', 'a', 'n', 'd', 'r', 'a', 'a', 'a', 'a']
E)None of these
'''

#Question 10
'''What will monkey_jump([1,[8,[],[9,[],[]]],[2,[3,[],[]],[4,[],[5,[7,[],[]],[]]]]]) return?'''
def datum(tree): return tree[0]
def left(tree): return tree[1]
def right(tree): return tree[2]
def isleaf(tree): return left(tree)==right(tree)==[]

def monkey_jump(tree):
    if isleaf(tree):
        return datum(tree)
    else:
        return monkey_jump(right(tree))
'''
A)1
B)2
C)7
D)9
E)None of these
'''
    
#Question 11
'''What is the output of the following code segment?'''
if "sahin">"saydim":
    print("michael",end=" ")
    if [99]>[98,97,96,95]:
        print("jordan",end=" ")
    else:
        print("poole",end=" ") if True>0.3 else "kuzma"
elif not None and "ekici"<"kayra" or 18//0:
    print("lebron",end=" ")
    if "Taylan"< "t" and -3==int(-3.8):
        print("james",end=" ")
    elif False==[]:
        print("harden",end=" ")
else:
    print("is the goat",end=" ")
'''
A)lebron james
B)lebron james is the goat
C)michael jordan 
D)michael jordan is the goat
E)None of these
'''
#Try to find the boolean values of the unexecuted parts of the code.

#Question 12
'''What is the output of the following code segment?'''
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
'''
A)10 6 10 25 10 14 10 6
B)10 6 10 25 10 14 6 10
C)10 6 10 6 10 29 10 6
D)4 6 6 6 10 29 10 6
E)None of these
'''

#Question 13
'''What is the output of the following code segment?'''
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
'''
A)pluto thug scott 54
B)scott thug pluto 54
C)54 pluto thug scott
D)54 scott thug pluto
E)pluto 54 thug scott
'''

#Question 14
'''What is the output of the following code segment?'''
def check(n):
    if n==1:
        return 1
    elif n==0:
        return 0
    else:
        return check(n-2)

print(map(check,[1,2,22,56,71,94,0,305])) 
'''
A)[1, 0, 0, 0, 1, 0, 0, 1]
B)[0, 1, 1, 1, 0, 1, 1, 0]
C)[False, True, True, True, False, True, True, False]
D)[True, False, False, False, True, False, False, True]
E)None of these
'''

#Question 15
'''What is the output of the following code segment?'''
C=[[0]*2]*3
for i in range(len(C)):
    for j in range(len(C[0])):
        C[i][j]=(i+1)*(j+1)

print(C) 
'''
A)[[1, 0], [1, 0], [1, 0]]
B)[[2, 4], [3, 4], [3, 6]]
C)[[1, 2], [2, 4], [3, 6]]
D)[[3, 6], [3, 6], [3, 6]]
E)None of these
'''
#Try
'''C=[]
for i in range(3):
    C+=[2*[0]]
for i in range(len(C)):
    for j in range(len(C[0])):
        C[i][j]=(i+1)*(j+1)

print(C)'''

#Question 16 
'''What is the output of the following code segment?'''
a=["kratos","atreus",["freya","odin","baldur"]]
b=a[:]
a[2].append("heimdal")
a.append("jormungandr")
a[1]="loki"

print(a,end=" - ") 
print(b)
'''
A)['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal']]
B)['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'atreus', ['freya', 'odin', 'baldur']]
C)['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'atreus', ['freya', 'odin', 'baldur', 'heimdal']]
D)['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr']
E)['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal', 'jormungandr'] - ['kratos', 'loki', ['freya', 'odin', 'baldur'], 'jormungandr']
'''

#Question 17
'''What is the output of the following code segment?'''
nums=[1,2.3,4,5.6,7.8,9.0,10,11.1,111]
for i in nums:
    if type(i)==float:
        nums.remove(i)
else:
    print(nums)
'''
A)[1, 4, 10, 111]
B)[1, 4, 7.8, 10, 111]
C)[1, 4, 9, 10, 111]
D)[2.3, 5.6, 7.8, 9.0, 11.1]
E)None of these
'''

#Question 18
'''What is the output of the following code segment?'''
p,r=13,"geralt"
q,s=13,"geralt"
l1,l2=[1,2,3],[1,2,3]
if id(p)==id(q):
    print("ciri",end=" ")
    if not id(l1)==id(l2) and id(r)==id(s):
        print("yennefer",end=" ")
        l1=l2
elif l1[0]==l2[0]:
    print("dandelion",end=" ")
    w=10/0
else:
    l1=l2+[999] 
if id(l1)==id(l2):
    print("regis",end=" ")
    l1=l2[:]
else:
    print("detlaff",end=" ")
print("henrietta",end=" ") if id(l1)==id(l2) else print("renfri",end=" ")
print("foltest") if id(l1[2])==id(l2[2]) else print("radovid")
'''
A)ciri yennefer regis renfri foltest
B)ciri detlaff henrietta foltest
C)ciri detlaff henrietta radovid
D)dandelion regis henrietta foltest
E)None of these
'''
#Try to find the boolean values of the unexecuted parts of the code.

#Question 19
'''What is the output of the following code segment?
Hint:
The tree looks something like this:
                    1
        2                       6
            3               7       8
        4       5                       9
                                            10
'''
def datum(tree): return tree[0]
def left(tree): return tree[1]
def right(tree): return tree[2]
def CreateQueue(): return []
def Enqueue(item, Queue): Queue.append(item)
def Dequeue(Queue): return Queue.pop(0)
def Front(Queue): return Queue[0]
def IsEmptyQueue(Queue): return Queue == []

def search_for_apple(T):
    Q=CreateQueue()
    Enqueue(T,Q)
    while not IsEmptyQueue(Q):
        if left(Front(Q)):
            Enqueue(left(Front(Q)),Q)
        if right(Front(Q)):
            Enqueue(right(Front(Q)),Q)
        print(datum(Dequeue(Q)),end=" ") 

search_for_apple([1,[2,[],[3,[4,[],[]],[5,[],[]]]],[6,[7,[],[]],[8,[],[9,[10,[],[]],[]]]]])
'''
A)1 2 3 4 5 6 7 8 9 10
B)1 2 6 3 7 8 4 5 9 10
C)1 6 2 8 7 3 9 5 4 10
D)1 6 8 9 10 7 2 3 5 4
E)None of these
'''

#Question 20
def fff(n):
    if n<=1:
        return 2
    else:
        return fff(n-1)*fff(n-2)

'''
Which one of the following statements is correct?

A)The function will enter an infinite loop for n=-2.
B)fff(4.7) will return 32.
C)An iterative implementation of the same function will have to use the stack abstract data-type.
D)A more efficient recursive version can be implemented to prevent recalculating the same values.
E)None of these
'''

#Question 21 [REDACTED]

#Question 22
'''What is the output of the following code segment?'''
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
'''
A)24+234^^1-*2/
B)24+23^4^1-*2/
C)24+23^34^*-2/
D)24+234^1-^*2/
E)24+234^^1*-2/
'''

#Question 23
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
        Push(eval(str(value_left)+ch+str(value_right)),S) if ch!="^" else Push(int(value_left)**int(value_right),S)
else:
    print(Top(S))
'''
Which one of the following statements is correct?

A)The above algorithm implemented in Python is called the 'Prefix Evaluation Algorithm'.
B)The code would function the same if we removed the 'if ch!="^" else Push(int(value_left)**int(value_right),S)' part.
C)Just like mathematics, the expressions in parentheses are evaluated first in Python.
D)The code will print '189'.
E)To get the input expression for the algorithm we have likely used Dijkstra's Shunting Yard Algorithm on an infix expression.
'''

#Question 24
'''What is the output of the following code segment?'''
def ismail(x):
    print("kartal",end=" ")
    return 5*x

def jose(x):
    print("mourinho",end=" ")
    return x**2

def aykut(x):
    print("kocaman",end=" ")
    return x//2

print(jose(3)*(ismail(4)+aykut(5)))
'''
A)mourinho kartal kocaman 198
B)kartal kocaman mourinho 198
C)mourinho kartal kocaman 202.5
D)kartal kocaman mourinho 202.5
E)None of these
'''

#Question 25
'''What is the output of the following code segment?'''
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
'''
A)4 3 2
B)3 2 1
C)2 2 1 
D)1 0 0
E)None of these
'''

'''
Answer Key:
Q1: B)['kanye']/['anti', 'hero']/['kanye', 'west']
Q2: A)['kanye', 'west'] ['anti', 'hero']
Q3: C)[[4, 5], [4, 5], [6, 7], [4, 5], [4, 5], [6, 7]]
Q4: D)[5, [8], []] - [6, [8], []]
Q5: D)[True, 19, 'taylan', 42, 5, 'yasin', 999, 2, 3, 4, False]
Q6: D)5
Q7: C)3 [[...], 2, 3, 4]
Q8: B)24
Q9: B)['k', 'a', 's', 'a', 'n', 'd', 'r', 'r', 'a', 'a', 'a']
Q10: E)None of these (IndexError)
Q11: A)lebron james
Q12: B)10 6 10 25 10 14 6 10
Q13: A)pluto thug scott 54
Q14: E)None of these (<map object at ...>)
Q15: D)[[3, 6], [3, 6], [3, 6]]
Q16: C)['kratos', 'loki', ['freya', 'odin', 'baldur', 'heimdal'], 'jormungandr'] - ['kratos', 'atreus', ['freya', 'odin', 'baldur', 'heimdal']]
Q17: B)[1, 4, 7.8, 10, 111]
Q18: A)ciri yennefer regis renfri foltest
Q19: B)1 2 6 3 7 8 4 5 9 10
Q20: D)A more efficient recursive version can be implemented to prevent recalculating the same values.
Q21: REDACTED
Q22: A)24+234^^1-*2/
Q23: E)To get the input expression for the algorithm we have likely used Dijkstra's Shunting Yard Algorithm on an infix expression.
Q24: A)mourinho kartal kocaman 198
Q25: C)2 2 1 
'''

#Special thanks to Yasin Aydın and Erdem Saydım for their help.