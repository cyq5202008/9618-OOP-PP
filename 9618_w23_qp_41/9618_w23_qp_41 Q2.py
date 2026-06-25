global Queue, HeadPointer , TailPointer
Queue = [""]*50 #store 50 id type string 1d array
HeadPointer = -1
TailPointer = 0

def Enqueue(Value):
    global Queue, HeadPointer , TailPointer
    if HeadPointer == -1:
        Queue[TailPointer] = Value
        HeadPointer = TailPointer
        TailPointer +=1
    else:
        if TailPointer != HeadPointer:
            Queue[TailPointer] = Value
            TailPointer +=1
            if TailPointer >= 50:
                TailPointer = 0
        else:
            print("Queue is full")

def Dequeue():
    global Queue, HeadPointer , TailPointer
    if HeadPointer == -1:
            print("Queue is empty")
            return "Empty"
    else:
        Value = Queue[HeadPointer]
        Queue[HeadPointer] = None
        HeadPointer +=1
        if HeadPointer >= 50:
            HeadPointer = 0

        if HeadPointer == TailPointer :
            HeadPointer = -1
            TailPointer = 0
        return Value

def ReadData():
    try:
        file = open("QueueData.txt", 'r')
        line = file.readline().strip()

        while line != "":
            Enqueue(line)
            line = file.readline().strip()
        file.close()
    except FileNotFoundError as e:
        print("File not Found", e)

class RecordData():
    def __init__(self,pID,pTotal):
        self.ID = pID
        self.Total = pTotal

global Records, NumberRecords
Records = [RecordData("",0) for i in range(50)] #store up to 50 of type record data
NumberRecords = 0 #store number of record currently in records

def TotalData():
    global Queue, HeadPointer , TailPointer, Records, NumberRecords
    Flag = False
    DataAccessed = Dequeue()
    if DataAccessed == "Empty":
        return
    if NumberRecords == 0:
        Records[NumberRecords].ID = DataAccessed
        Records[NumberRecords].Total = 1
        Flag = True
        NumberRecords += 1
    else:
        for X in range(0,NumberRecords):
            if Records[X].ID == DataAccessed:
                Records[X].Total += 1
                Flag = True
    if Flag == False:
        Records[NumberRecords].ID = DataAccessed
        Records[NumberRecords].Total = 1
        NumberRecords += 1

def OutputRecords():
    global Queue, HeadPointer , TailPointer, Records, NumberRecords
    for i in range(NumberRecords):
        print("ID "+ str(Records[i].ID), "Total "+  str(Records[i].Total))

ReadData()
while HeadPointer != -1:
    TotalData()
OutputRecords()