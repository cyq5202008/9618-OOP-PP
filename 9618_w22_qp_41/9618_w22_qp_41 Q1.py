#1a
# DECLARE DATAARRAY is an Array that can store 100 integer
DataArray = []*100

#1b
def ReadFile():
    global DataArray
    try:
        file = open("C:/Users/Jayden/OneDrive/Documents/9618/IntegerData.txt",'r')
        line = file.readline().strip()
        while line != "":
            Data = int(line)
            DataArray.append(Data)
            line = file.readline().strip()
    except FileNotFoundError as e:
        print(f"File not found!{e}")
    except IOError as e:
        print(f"File not Found! {e}")



#1c
def FindValues():
    global DataArray
    ValueToSearch = int(input("Please input a whole Number from 0 - 100: "))
    NumberOfTimes = 0
    for i in range (0, len(DataArray)):
        if DataArray[i] == ValueToSearch:
            NumberOfTimes += 1
    return NumberOfTimes

#1di
ReadFile()
print("There are 61, ", FindValues(), "in the Array")

# #1dii
# Please input a whole Number from 0 - 100: 61
# There are 1 in the Array


#1e
def BubbleSort():
    global DataArray
    top = len(DataArray)
    UpperBound = len(DataArray)
    Bottom = 0
    Swap = True
    while Swap == True and  top > Bottom :
        Swap = False
        for i in range (0,top-1):
            if DataArray[i] > DataArray[i+1]:
                Swap = True
                DataArray [i],DataArray[i+1]= DataArray [i+1],DataArray[i]
        top -= 1
    print(DataArray)
BubbleSort()
#[2, 2, 3, 4, 6, 7, 8, 8, 8, 11, 13, 14, 14, 16, 18, 19, 21, 22, 23, 25, 25, 26, 26, 26, 27, 27, 29, 30, 33, 34, 34, 35, 36, 37, 38, 40, 40, 40, 41, 41, 41, 43, 44, 47, 49, 49, 50, 51, 52, 52, 53, 53, 54, 54, 54, 56, 58, 58, 58, 59, 59, 60, 60, 61, 61, 63, 64, 65, 69, 69, 69, 70, 70, 70, 72, 72, 73, 73, 74, 75, 75, 78, 79, 80, 81, 82, 82, 83, 84, 85, 86, 88, 92, 94, 98, 99, 99, 99, 100, 100]