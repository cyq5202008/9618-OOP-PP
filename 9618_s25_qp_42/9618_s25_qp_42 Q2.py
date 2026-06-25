class NewRecord():
    def __init__(self, pKey, pItem1, pItem2):
        self.Key = pKey
        self.Item1 = pItem1
        self.Item2 = pItem2
    def GetKey (self):
        return self.Key
    def Item1(self):
        return self.Item1

global HashTable, Spare
HashTable=[None] *200 #declare array 1d with 200 elements for records
Spare = [None] *200 #declare array 1d with 200 elements for records

def Initialise():
    for i in range(200):
        HashTable[i] = -1
        Spare[i] = -1

def CalculateHash(pkeyfield):
    pkeyfield = pkeyfield%200
    return pkeyfield

def InsertIntoHash(pRecord):
    global HashTable, Spare
    HashValue = CalculateHash(pRecord.GetKey())
    if HashTable[HashValue] == -1:
        HashTable[HashValue] = pRecord
    else:
        for x in range(200):
            if Spare[x] == -1:
                Spare[x]= pRecord
                break

def CreateHashTable():
    try:
        file= open("C:/Users/IT12/OneDrive/Documents/9618/9618_s25_qp_42/HashData.txt")
        line= file.readline().strip()
        while line != "":
            Data = line.split(",")
            InsertIntoHash(NewRecord(int(Data[0]), int(Data[1]), int(Data[2])))
            line = file.readline().strip()
        file.close()
    except IOError as e:
        print("File Not Found", e)

def PrintSpare():
    for i in range(200):
        if Spare[i] != -1:
            print(Spare[i].GetKey())

Initialise() 
CreateHashTable() 
PrintSpare() 