queue = []

#enqueue
def enqueue(value):
    queue.append(value)
    print(value, "inserted")

def dequeue():
    if isEmpty():
        print("Queue is Empty")
    else:
        print(queue.pop(0), "removed")

#peek: see the front element

def peek():
    if isEmpty():
        print("Queue is Empty")
    else:
        print("Front: ", queue[0])

#rear: see the last element
def rear():
    if isEmpty():
        print("Queue is Empty")
    else:
        print("Rear:", queue[-1])


def isEmpty():
    return len(queue)==0

enqueue(10)
enqueue(20)
enqueue(30)
peek()
dequeue()
print("Queue", queue)
print("Is Empty?", isEmpty())