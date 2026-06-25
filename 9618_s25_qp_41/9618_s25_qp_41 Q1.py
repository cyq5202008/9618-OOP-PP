#a
global Queue , HeadPointer , TailPointer , NumberItems
Queue = [-1] * 20
HeadPointer = -1 #Declare HeadPointer to the first element in the queue
TailPointer = -1 #Declare TailPointer to the last element in the queue
NumberItems = 0 #Declare NumberItemm to sore the number of items in the queue

#b
def Enqueue(Value):
    global HeadPointer, TailPointer , NumberItems
    if NumberItems == 20:
        return False
    else:
        if NumberItems == 0:
            HeadPointer = 0
            TailPointer = 0
        else:
            if TailPointer == 19:
                TailPointer = 0
            else:  
                TailPointer += 1
        Queue[TailPointer] = Value
        NumberItems += 1
        return True

#c
for i in range (1,26):
    if Enqueue(i) == True:
        print(i, "Successful")
    else:
        print(i, "Unsuccessful")

#d
def Dequeue():
    global HeadPointer, TailPointer , NumberItems
    if NumberItems == 0:
        return -1
    else:
        Temp = Queue[HeadPointer]
        Queue[HeadPointer] = -1
        if HeadPointer == 19:
            HeadPointer = 0
        else:
            HeadPointer += 1  
        NumberItems -= 1
        return Temp

#e
print(Dequeue())
print(Dequeue())