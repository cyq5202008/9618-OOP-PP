#a
global HeadPointer , TailPointer 

Queue = [-1] * 50
HeadPointer = -1 #Declare Pointer store the index of this first element
TailPointer = -1 #Declare Pointer store the index of this last element

NumberOfItems = 0
def Enqueue(Item):
    global NumberOfItems , HeadPointer , TailPointer 
    if NumberOfItems == 0:
        HeadPointer = 0
        TailPointer = 0
    if NumberOfItems == 50:
        return False
    else:
        if TailPointer > 49:
            TailPointer = 0
        Queue[TailPointer] = Item
        TailPointer += 1
        NumberOfItems += 1
        return True
    
def DeQueue():
    global NumberOfItems , TailPointer , HeadPointer
    if NumberOfItems == 0 :
        return -1
    else:
        item = Queue[HeadPointer]
        Queue[HeadPointer] = -1
        HeadPointer += 1

        if HeadPointer == 50:
            HeadPointer = 0
        NumberOfItems -= 1
        return item
    


def CreateQueue():
    try:
        file = open("C:/Users/IT12/OneDrive/Documents/9618/Queue/QueueData.txt", 'r')
        Full = False
        line = file.readline().strip()
        while line != "" and Full == False:
            value = int(line)
            if Enqueue(value) == False:
                print("Queue Full")
                Full = True
            else:
                line = file.readline().strip()

        file.close()

    except FileNotFoundError as e:
        print("File Not Found", e)
    except IOError as e:
        print("File Error", e)

CreateQueue()
print(Queue)


Total = 0
Count = NumberOfItems
for i in range(Count):
    Value  = DeQueue()

    if Value != -1:
        Total += Value


print(Total)
