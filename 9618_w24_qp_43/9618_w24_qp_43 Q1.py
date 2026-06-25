def ReadData():
    Array = []
    try:
        file = open("Data.txt",'r')
        line = file.readline().strip()
        while line != "":
            Array.append(line)
            line = file.readline().strip()
        file.close()       
        return Array
    except IOError as e:
        print("File not Found", e)

def FormatArray(ArrayOfString):
    line = ""
    for i in range (len(ArrayOfString)):
        line = line + " " + str(ArrayOfString[i])
    return line

StoredArray = ReadData()
print(FormatArray(StoredArray))


def CompareStrings(String1, String2):
    Count = 0
    while Count < len(String1) and Count < len(String2):
        if String1[Count] > String2[Count]:
            return 2
        elif String1[Count] < String2[Count]:
            return 1
        Count += 1

    if len(String1) > len(String2):
        return 2
    else:
        return 1

def Bubble(ArrayOfStrings):
    for x in range (len(ArrayOfStrings)):
        for y in range(len(ArrayOfStrings) - 1):
            Value = CompareStrings(ArrayOfStrings[y],ArrayOfStrings[y+1])
            if Value == 2:
                ArrayOfStrings[y],ArrayOfStrings[y+1] = ArrayOfStrings[y + 1 ],ArrayOfStrings[y]
    return ArrayOfStrings
    

Array = Bubble(StoredArray)
print(FormatArray(Array))