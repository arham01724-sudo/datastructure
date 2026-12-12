stack = []

def push(value):
    stack.append(value)
    print(value, "pushed into stack")



def Pop():
    if len(stack)==0:
        print("Stack is empty")
    else:
        print("Popped:", stack.pop())




def isEmpty():
    return len(stack) == 0

#peek function\ top element show
def peek():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Top Element:", stack[-1])
push(10)
push(90)
push(30)
peek()
Pop()
Pop()
peek()
Pop()
peek()
print("Stack:",stack)
print("Is stack empty?", isEmpty())