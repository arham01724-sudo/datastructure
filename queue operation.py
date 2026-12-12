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

def isEmpty():
    return len(queue)==0

enqueue(10)
enqueue(20)
dequeue()
print("Queue", queue)
print("Is Empty?", isEmpty())