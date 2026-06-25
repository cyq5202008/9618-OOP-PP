def RecursiveCount(DataToFind, ArrayCopy, NumberElements): 
    if NumberElements > 0: 
        NewArray = ArrayCopy[1:] 
        if ArrayCopy[0] == DataToFind:      
            return 1 + RecursiveCount(DataToFind, NewArray, NumberElements - 1) 
        else: 
            return RecursiveCount(DataToFind, NewArray, NumberElements - 1) 
    else: 
        return 0
DataArray = [0,5,1,2,5,9,9,6,5,0]
NumberElements = 10
DataToFind = 0
print(RecursiveCount(DataArray, NumberElements, DataToFind))


String = "x=0;y=1;x=x+y;y++;"
def SplitData(pString):
    global String
    StringArray = []
    StringStore = ""
    while pString != "":
        if str(pString[:1]) != ";":
            StringStore = StringStore + str(pString[:1])
            pString = pString[1:]
        else:
            StringArray.append(StringStore)
            pString = pString[1:]
            StringStore = ""
    return StringArray

Array= SplitData(String)
for i in range (len(Array)):
    print(Array[i])
