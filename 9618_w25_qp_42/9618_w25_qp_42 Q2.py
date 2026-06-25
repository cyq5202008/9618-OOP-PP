import random
Arr=[-1]*20 #declare 1d array with 20 elements
for i in range (20):
    Arr[i]= random.randint(0,100)

def PrintArray(pArr):
    line = ""
    for i in range (len(pArr)):
        line = line+ " " + str(pArr[i])
    print(line)

def BubbleSort(pArr):
    Swap = True
    Top = len(pArr) -1
    while Swap == True:
        Swap = False
        for i in range(Top):
            if pArr[i] > pArr[i+1]:
                pArr[i], pArr[i+1]= pArr[i+1], pArr[i]
                Swap = True
        Top -= 1
    return pArr

    
PrintArray(Arr)
BubbleSort(Arr)
print("Sorted: ")
PrintArray(Arr)

def RecursiveBinarySearch(pArr,pLB,pUB,pint):
    if pArr == []:
        return -1
    if pLB > pUB:
        return -1
    if pLB <= pUB:
        mid = int((pUB+pLB)/2)
        if pArr[mid] == pint:
            return mid
        elif pArr[mid] < pint:
            return RecursiveBinarySearch(pArr,mid+1,pUB,pint)
        elif pArr[mid] > pint:
            return RecursiveBinarySearch(pArr,pLB,mid-1,pint)
    


ValueToSearch = int(input("Please enter the Number you want to Search from the Array: "))
Value = RecursiveBinarySearch(Arr,0,19,ValueToSearch)
if Value != -1:
    print("Found at position", Value)
else:
    print("Not Found")