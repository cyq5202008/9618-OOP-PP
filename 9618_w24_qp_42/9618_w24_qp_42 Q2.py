class Queue():
    def __init__(self):
        self.QueueArray = [-1]*100 #declare 1d Array up to 100 values
        self.HeadPointer = -1 #Declare integer Pointer
        self.TailPointer = 0 #Declare integer Pointer


TheQueue = Queue()

def Enqueue(AQueue,TheData):
    if AQueue.HeadPointer == -1:
        AQueue.QueueArray[AQueue.TailPointer] = TheData
        AQueue.HeadPointer =0
        AQueue.TailPointer = AQueue.TailPointer + 1
        return 1
    else:
        if AQueue.TailPointer > 99:
            return -1
        else:
           AQueue.QueueArray[AQueue.TailPointer] = TheData
           AQueue.TailPointer = AQueue.TailPointer + 1 

           return 1

def ReturnAllData(AQueue):
    Continue = True
    Current = AQueue.HeadPointer
    line = ""
    while Continue == True:
        if AQueue.QueueArray[Current] != -1:
            line = line + str(AQueue.QueueArray[Current]) + " "
            Current += 1
            if Current > 99:
                Current = 0
        else:
            Continue = False
    return line


for i in range(10):
    flag = False
    while flag == False:
        Value = int(input("Please enter value to add to stack:"))
        if Value > 0:
            Placed = Enqueue(TheQueue,Value)
            if Placed == -1:
                print("Stack is Full")
            else:
                print(Value, "is sucessfully added")
            flag = True

print(ReturnAllData(TheQueue))
    

def Dequeue(AQueue):
    if AQueue.HeadPointer == -1:
         return -1
    else:
        Pointer = AQueue.TailPointer
        AQueue.TailPointer -= 1
        if  AQueue.TailPointer < 0:
            AQueue.TailPointer = 99
        return AQueue.QueueArray[Pointer] 

Value = Dequeue(TheQueue)
if Value == -1:
    print("Queue Empty")
else:
    print(Value)

Value = Dequeue(TheQueue)
if Value == -1:
    print("Queue Empty")
else:
    print(Value)

Dequeue(TheQueue)
Dequeue(TheQueue)
print(ReturnAllData(TheQueue))
