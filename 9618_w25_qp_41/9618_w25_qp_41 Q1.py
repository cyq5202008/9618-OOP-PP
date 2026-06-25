import random
#a
Stack = [None]*30 #declare stack of array with 30 elements
TopOfStack = -1 #declare top of stack as pointer

#b
def Push(item):
    global TopOfStack , Stack
    if TopOfStack >= 29:
        return False
    else:
        TopOfStack += 1
        Stack[TopOfStack] = item
        return True

#c
def Pop():
    global TopOfStack, Stack
    if TopOfStack  == -1:
        return -999
    else:
        Value = Stack[TopOfStack]
        Stack[TopOfStack] = None
        TopOfStack -= 1
        return Value

#d
for x in range(40):
    Successful = Push(random.randint(0,1000))
    if Successful == False:
        print("Stack full")
        break

#e

def FindValues():
    global TopOfStack, Stack
    value = Pop()
    minVal = value
    maxVal = value
    while TopOfStack != 1:
        value = Pop()
        if minVal < value:
            minVal = value
        if maxVal > value:
            maxVal = value
    print("The minimum value is", minVal)
    print("The maximum value is", maxVal)

FindValues()
