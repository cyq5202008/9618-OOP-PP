#a
global Stack, TopOfStack
Stack = [-1] * 20 #DECLARE ARRY
TopOfStack = -1 #DECLARE TOP OF STACK = -1

#b 
def Push(item):
    global TopOfStack
    if TopOfStack == 19:
        return -1
    else:
        TopOfStack += 1
        Stack[TopOfStack] = item
        return 1

#c
def Pop():
    global TopOfStack
    if TopOfStack == -1:
        return -1
    else:
        temp = Stack[TopOfStack]
        Stack[TopOfStack] = -1
        TopOfStack -= 1
        return temp
    
#d
def ReadData(FileName):
    
    try:
        file = open(FileName, 'r')
        line = file.readline().strip()
        
        while line != "":
            if Push(line) == -1:
                print("Stack is full and cannot be added anymore")
                break
            line = file.readline().strip()
        
        file.close()
    except FileNotFoundError as e:
        print("File not Found", e)
    except IOError as e:
        print("File not Found" , e)
 

#e
def Calculate():
    global TopOfStack
    Total = Pop()
    if Total == -1:
        return "Stack empty"
    Total = int(Total)
    while TopOfStack != -1:
        Operator = Pop()
        if Operator == -1:
            break
        Value = Pop()
        Value = int(Value)
        if Operator == "+":
            Total = Total + Value
        elif Operator == "-":
            Total = Total - Value
        elif Operator == "*":
            Total = Total * Value
        elif Operator == "/":
            Total = Total / Value
        elif Operator == "^":
            Total = Total ** Value
    return Total

#f
# C:/Users/IT12/OneDrive/Documents/9618/Stack/StackData.txt
# C:/Users/IT12/OneDrive/Documents/9618/Stack/SecondStack.txt
FileName = input("Please Enter the file name you want to use:")
ReadData(FileName)
print(Calculate())


