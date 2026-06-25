#a
global Rows
global Data
Data = []
Rows = 0

#b
def SetUp():
    global Rows, Data
    Flag = True
    while Flag == True:
        QuantRow = int(input("Please enter the amount of rows: "))
        if QuantRow > 1 and QuantRow < 5: 
            Flag = False
    Rows = QuantRow 
    Data = [[-1,-1,-1,-1] for i in range(QuantRow)]
    for i in range (QuantRow):
        for x in range(4):
            Data[i][x] = int(input("Enter data to enter into the 2d array: "))

#ci  
SetUp()
print(Data)
# Please enter the amount of rows3
# Enter data to enter into the 2d array15
# Enter data to enter into the 2d array22
# Enter data to enter into the 2d array3
# Enter data to enter into the 2d array8
# Enter data to enter into the 2d array4
# Enter data to enter into the 2d array12
# Enter data to enter into the 2d array18
# Enter data to enter into the 2d array21
# Enter data to enter into the 2d array9
# Enter data to enter into the 2d array6
# Enter data to enter into the 2d array17
# Enter data to enter into the 2d array5
# [[15, 22, 3, 8], [4, 12, 18, 21], [9, 6, 17, 5]]

#di
def BubbleSort():
    global Data , Rows
    for i in range (Rows):
        for x in range(4):
            for y in range(3):
                if Data[i][y] > Data[i][y+1]:
                    Data[i][y] , Data[i][y+1] = Data[i][y+1] , Data[i][y]

#dii
BubbleSort()
print(Data)

# Please enter the amount of rows2
# Enter data to enter into the 2d array11
# Enter data to enter into the 2d array4
# Enter data to enter into the 2d array9
# Enter data to enter into the 2d array2
# Enter data to enter into the 2d array8
# Enter data to enter into the 2d array12
# Enter data to enter into the 2d array6
# Enter data to enter into the 2d array1
# [[11, 4, 9, 2], [8, 12, 6, 1]]
# [[2, 4, 9, 11], [1, 6, 8, 12]]

def RecursiveBinarySearch(Row, DataToFind, Low, High):
    global Rows, Data
    if Low > High:
        return -1
    Mid = int((Low + High)/2)
    if DataToFind == Data[Row][Mid]:
        return Mid
    elif DataToFind > Data[Row][Mid]:
        return RecursiveBinarySearch(Row, DataToFind, Mid + 1, High)
    else:
        return RecursiveBinarySearch(Row, DataToFind, Low, Mid - 1)
    
SearchRow = int(input("Enter the search row: "))
SearchElement = int(input("Enter the search element: "))
Value = RecursiveBinarySearch(SearchRow -1, SearchElement, 0, len(Data[SearchRow - 1 ])-1) 

if Value != -1:
    print(Value + 1)
else:
    print(-1)

# Please enter the amount of rows: 3
# Enter data to enter into the 2d array: 5
# Enter data to enter into the 2d array: 12
# Enter data to enter into the 2d array: 13
# Enter data to enter into the 2d array: 8
# Enter data to enter into the 2d array: 3
# Enter data to enter into the 2d array: 11
# Enter data to enter into the 2d array: 18
# Enter data to enter into the 2d array: 2
# Enter data to enter into the 2d array: 19
# Enter data to enter into the 2d array: 6
# Enter data to enter into the 2d array: 7
# Enter data to enter into the 2d array: 15
# [[5, 12, 13, 8], [3, 11, 18, 2], [19, 6, 7, 15]]
# [[5, 8, 12, 13], [2, 3, 11, 18], [6, 7, 15, 19]]
# Enter the search row: 2
# Enter the search element: 18
# 4


# Please enter the amount of rows: 3
# Enter data to enter into the 2d array: 5
# Enter data to enter into the 2d array: 12
# Enter data to enter into the 2d array: 13
# Enter data to enter into the 2d array: 8
# Enter data to enter into the 2d array: 3
# Enter data to enter into the 2d array: 11
# Enter data to enter into the 2d array: 18
# Enter data to enter into the 2d array: 2
# Enter data to enter into the 2d array: 19
# Enter data to enter into the 2d array: 6
# Enter data to enter into the 2d array: 7
# Enter data to enter into the 2d array: 15
# [[5, 12, 13, 8], [3, 11, 18, 2], [19, 6, 7, 15]]
# [[5, 8, 12, 13], [2, 3, 11, 18], [6, 7, 15, 19]]
# Enter the search row: 3
# Enter the search element: 2
# -1

  