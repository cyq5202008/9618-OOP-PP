Arr = [2,3,5,7,4,1,6] #Array size 7 of integer
UB = len(Arr)
LB = 0 #int

for i in range (1 ,UB):
    key = Arr[i] #str
    j = i-1 #int
    while j > -1 and Arr[j] > key:
        Arr[j+1] = Arr[j]
        j -= 1
    Arr[j+1] = key

print(Arr)

# DECLARE i,j :INTEGER
# DECLARE Arr : ARRAY [0:5] OF INTEGER
# DECLARE Key: INTEGER
# For i <- 1 TO UB:
#     key<- Arr[i]
#     j <- i-1
#     while j > -1 and Arr[j] > key DO
#         Arr[j+1] <- Arr[j]
#         j <- j-1
#     Arr[j+1] <- key
# Next i


# def InsertionSort(List):
#     n = range(1,len(List))
#     for i in n:
#         valsort = List[i]
#         while List[i]< valsort and i > 0:
#             List[i],List[i-1] = List[i-1],List[i]
#             i -= 1
#     return List  
# print(InsertionSort([1,2,3,4,9,23,34,5,6,7,8,5,3,2]))
