#a
global Stack
Stack = ["-1"]*20
TopOfStack = -1

#b
def Push(Item):
    global Stack , TopOfStack
    if TopOfStack == -1:
        TopOfStack = 0
    if TopOfStack < 20 :
        Stack[TopOfStack] = Item
        TopOfStack += 1
        return 1
    
    return -1

def Pop():
    global Stack, TopOfStack
    if TopOfStack <= 0:
        return -1
    TopOfStack -= 1
    Item = Stack[TopOfStack]
    Stack[TopOfStack] = "-1"

    return Item

def ReadData(FileName):
    try:
        file = open(FileName,'r')
        line = file.readline().strip()
        while line != "":
            if Push(line) == -1:
                print("Stack is full")
            line = file.readline().strip()

    except FileNotFoundError as e:
        print("File not found", e  )
    except IOError as e:
        print("FIle not Found",e)

def Calculate():
    Operation = ""
    Value = 0
    Total = int(Pop())
    Operation = Pop()
    Value = int(Pop())
    while  Value != -1 and Operation != -1:
        if Operation == "+":
            Total += Value
        elif Operation == "-":
            Total -= Value
        elif Operation == "/":
            Total = Total / Value
        elif Operation == "*":
            Total = Total * Value
        elif Operation == "^":
            Total = Total ** Value
        Operation = Pop()
        Value = int(Pop()) 
    return Total

File = input("Please enter the file name: ")
ReadData(File)
Value = Calculate()
print(Value)