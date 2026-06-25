class Record ():
    def __init__ (self,pKey,pData):
        self.Key = pKey #int
        self.Data =pData #str
HashTable =[]    
def InitialiseHashTable():
    global HashTable
    HashTable = [[None]*10 for i in range(100)]

def Hash(key):
    return key // 100

def InsertData(RecordData):
    global HashTable
    HashValue = Hash(RecordData.Key)

    for i in range (10):
        if HashTable[HashValue][i] == None:
            HashTable[HashValue][i]= RecordData
            return

def ReadData():
    try:
        file = open("C:/Users/IT12/OneDrive/Documents/9618/HashTableData.txt" ,'r')
        line = file.readline().strip()
        while line != "":
            String = line
            Array = String.split(",")
            InsertData(Record(int(Array[0]), Array[1]))
            line = file.readline().strip()
        file.close()
    except FileNotFoundError as e :
        print("File Not Found", e)
    except IOError as e:
        print("File Not Found", e)

def GetRecord(key):
    global HashTable
    value = Hash(key)
    for i in range(10):
        if HashTable[value][i] is not None:
            if HashTable[value][i].Key == key:
                return HashTable[value][i].Data
    return "Not Found"

InitialiseHashTable() 
ReadData()
for i in range (5):
    KeyValue = int(input("Enter Integer key field"))
    print(GetRecord(KeyValue))


