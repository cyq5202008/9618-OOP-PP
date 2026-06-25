def ReadData():
    filename = input("Please enter the File Name: ")
    try:
        file = open(filename, 'r')
        line = file.readline().strip()
        IntColourArray = []
        while line != "" :
            IntColourArray.append(line)
            line = file.readline().strip()
        file.close()
        return IntColourArray
    except IOError as e:
        print("File not found" , e)
        return []

def SplitData(DataArray):
    BlueArray = []
    RedArray = []
    GreenArray = []
    OrangeArray = []
    YellowArray = []
    PinkArray = []
    for i in range(len(DataArray)):
        List = DataArray[i].split(",")
        if List[1] == "red":
            RedArray.append(int(List[0]))
        elif List[1] == "blue":
            BlueArray.append(int(List[0]))
        elif List[1] == "green":
            GreenArray.append(int(List[0]))
        elif List[1] == "yellow":
            YellowArray.append(int(List[0]))
        elif List[1] == "orange":
            OrangeArray.append(int(List[0]))
        elif List[1] == "pink":
            PinkArray.append(int(List[0]))
    StoreData(RedArray, "Red.txt")
    StoreData(BlueArray, "Blue.txt")
    StoreData(OrangeArray, "Orange.txt")
    StoreData(YellowArray, "Yellow.txt")
    StoreData(PinkArray, "Pink.txt")
    StoreData(GreenArray, "Green.txt")
    

def StoreData(DataToStore, Filename):
    try:
        file = open(Filename ,'a')
        for i in range(len(DataToStore)):
            file.write(str(DataToStore[i]) + "\n")
    except IOError as e:
        print("File not found" , e)

Value = ReadData()
SplitData(Value)