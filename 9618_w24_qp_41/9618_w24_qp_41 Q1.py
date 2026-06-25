
def ReadData():
    try:
        file = open("Data.txt", 'r')
        line = file.readline().strip()
        ColourArray = []
        while line != "" :
            ColourArray.append(line)
            line = file.readline().strip()
        file.close()
        return ColourArray
    except IOError as e:
        print("File not found" , e)
        return []
    
def FormatArray(DataArray): 
    Output = "" 
    for x in range(len(DataArray)): 
        Output = Output + str(DataArray[x]) + " " 
    return Output

Array1 = ReadData()
print(FormatArray(Array1))

 
def CompareStrings(FirstString, SecondString): 
    Count = 0 
    Flag = True
    while Flag == True: 
        if FirstString[Count] < SecondString[Count]: 
            return 1 
        elif FirstString[Count] > SecondString[Count]: 
            return 2 
        else: 
            Count = Count + 1 

def Bubble(DataArray):
    for x in range(len(DataArray)): 
        for y in range(len(DataArray) - 1): 
            Result = CompareStrings(DataArray[y], DataArray[y + 1]) 
            if Result == 2: 
                DataArray[y], DataArray[y+1] = DataArray[y+1], DataArray[y] 
    return DataArray 

BubbleArray = Bubble(Array1) 
print(FormatArray(BubbleArray)) 