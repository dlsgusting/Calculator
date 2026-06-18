# test
def add(current, num):
    return current + num

def subtract(current, num):
    return current - num

def multiply(current, num):
    return current * num

def divide(current, num):
    return current / num

operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "=": 0
}

running = True



def operation():
    print("Choose operation: +, -, *, /, =")
    op = input()
    while op not in operations:
        print("Invalid operation. Choose operation: +, -, *, /, =")
        op = input()

    return op

def isNumber():
    try:
        print("Choose a number")
        num = int(input())
        return num
    except ValueError:
        print("Not a number")
        num = isNumber()
        return num
        
current = isNumber()

while running:
    op = operation()

    if op != "=":
        num = isNumber()
        while op == "/" and num == 0:
            print("can't divide with 0")
            num = isNumber()
        selected = operations[op]
        current = selected(current, num)
    else:
        running = False
        print(f"The result is {current}")


