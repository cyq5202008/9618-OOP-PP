#a
DataArray = [0,3,4,56,67,44,43,32,31,345,45,6,54,1] #Declare Data Array and initialise with data

#b
def InsertionSort(Array):
    NumberOfItems = len(Array)
    for i in range (1 ,NumberOfItems):
        key = Array[i] #int
        j = i-1 #int
        while j > -1 and Array[j] > key:
            Array[j+1] = Array[j]
            j -= 1
            Array[j+1] = key
    return Array

#c
def OutputArray(Array):
    ListString = ""
    for i in range (len(Array)):
        ListString = ListString + str(Array[i]) + " "
    print (ListString)

#di
OutputArray(DataArray)
OutputArray(InsertionSort(DataArray))

#e
def Search(DataArray, ItemToFind):
    low = 0
    high = len(DataArray) -1
    Found = False
    while low <= high and Found == False:
        mid = (low+high)//2
        if DataArray[mid] == ItemToFind:
            Found = True
            return mid
        else:
            if DataArray[mid] < ItemToFind:
                low = mid + 1
            else:
                high = mid - 1
    if Found == False:
        return -1
    
#fi

if Search(DataArray,0) != -1:
    print("item is found. ")
else:
    print("item is not found.")
if Search(DataArray,345) != -1:
    print("item is found. ")
else:
    print("item is not found.")
if Search(DataArray,67) != -1:
    print("item is found. ")
else:
    print("item is not found.")
if Search(DataArray,2) != -1:
    print("item is found. ")
else:
    print("item is not found.")