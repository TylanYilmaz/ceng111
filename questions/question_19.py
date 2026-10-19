# CENG111 - Question 19
# Questions by Taylan Yılmaz (2025).
# What is the output of the following code segment?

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

search_for_apple(
    [1,[2,[],[3,[4,[],[]],[5,[],[]]]],
       [6,[7,[],[]],[8,[],[9,[10,[],[]],[]]]]])

# A) 1 2 3 4 5 6 7 8 9 10
# B) 1 2 6 3 7 8 4 5 9 10
# C) 1 6 2 8 7 3 9 5 4 10
# D) 1 6 8 9 10 7 2 3 5 4
# E) None of these
