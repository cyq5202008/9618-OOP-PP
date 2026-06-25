global Queue
global QueueHead
global QueueTail
global NumberItems
Queue = [""]*100
QueueHead = -1
QueueTail = -1
NumberItems = 0

def Enqueue(Value):
    global QueueHead, QueueTail ,NumberItems, Queue
    if NumberItems >= 100:
        return False
    if QueueTail == -1:
        QueueHead = 0
        QueueTail = 0
    Queue[QueueTail] = Value
    QueueTail += 1
    NumberItems += 1
    if QueueTail >= 100:
        QueueTail = 0
    return True

def Dequeue():
    global QueueHead, QueueTail ,NumberItems, Queue
    if NumberItems <= 0:
        return "False"
    String = Queue[QueueHead]
    Queue[QueueHead]  = ""
    QueueHead += 1 
    NumberItems -= 1
    if QueueHead == QueueTail:
        QueueHead = -1
        QueueTail = -1
    return String

def ReadData():
    try:
        file= open("BinaryData.txt", 'r')
        line = file.readline().strip()
        while line != "":
            if Enqueue(line) == True:
                line = file.readline().strip()
        file.close()
    except IOError as e:
        print("File Not Found", e)

def Compress():
    global QueueHead, QueueTail ,NumberItems, Queue, NewString
    line = Dequeue()
    while line != "False":
        Count = 1
        Value = Dequeue()
        while line == Value:
            Count += 1
            Value = Dequeue() 
        NewString += str(line) + str(Count)
        line = Value
    return NewString

NewString = ""
ReadData()
print(Compress())



