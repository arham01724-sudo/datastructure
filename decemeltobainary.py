number = 13
stack = []

while number > 0:
    remainder = number % 2 
    stack.append(remainder)
    number = number // 2

print("Binart:", end= " ")

while len(stack)>0:
    print(stack.pop(), end="")