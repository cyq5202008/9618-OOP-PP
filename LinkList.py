# StartPointer = -1
# HeapPointer = 0
# Data = [None] * 7
# Pointers = [0] * 7
# for i in range (0,6):
#     Pointers[i] = i + 1 
# Pointers[len(Data)- 1] = -1
# def AddToLinkList(item):
#     global StartPointer, HeapPointer 
#     if HeapPointer == -1 :
#         print("Link list is full")
#     else:
#         TemporaryPointer = StartPointer
#         StartPointer = HeapPointer
#         Data[StartPointer] = item
#         HeapPointer = Pointers[HeapPointer]
#         Pointers[StartPointer] = TemporaryPointer
# for i in range (0, 7):
#     InputArray = int(input("Enter the Value into the link list: "))
#     AddToLinkList(InputArray)


# Data = [5,3,6,4,2,9]
# Pointers = [-1,0,1,2,3,4]
# StartPointer = 5
# HeapPointer = -1
# print(Pointers)
# print(Data)
# def Search(item):
#     global StartPointer, PreviousPointer
#     SearchPointer = StartPointer
#     Found = False
#     while SearchPointer != -1 and Found == False:
#         if Data[SearchPointer] == item:
#             Found = True
#         else:
#             PreviousPointer = SearchPointer
#             SearchPointer = Pointers[SearchPointer]
#     return Found
# ValueSearch = int(input("input a value: "))
# if Search(ValueSearch):        
#     print("It is found.")
# else:
#     print("It is not found in the LinkList")
# print(Pointers)
# print(Data)


Data = [5,3,6,4,2,9]
Pointers = [-1,0,1,2,3,4]
StartPointer = 5
HeapPointer = -1
print(Pointers)
print(Data)
def Search(item):
    global StartPointer, PreviousPointer
    PreviousPointer = -1
    SearchPointer = StartPointer
    Found = False
    while SearchPointer != -1 and Found == False:
        if Data[SearchPointer] == item:
            Found = True
        else:
            PreviousPointer = SearchPointer
            SearchPointer = Pointers[SearchPointer]
    return Found, PreviousPointer, SearchPointer

def RemoveNode(item):
    global StartPointer, HeapPointer
    Found, PreviousPointer, CurrentPointer = Search(item)
    if not Found:
        print("Item not found.")
        return False
    else:
        print(CurrentPointer)
        print(PreviousPointer)
        Data[CurrentPointer] = 0
        temp =  Pointers[CurrentPointer]
        Pointers[CurrentPointer] = HeapPointer   
        HeapPointer = CurrentPointer

        if PreviousPointer == -1:
            StartPointer = temp
        else: 
            Pointers[PreviousPointer] = temp
                
    
    print("Updated Pointers:", Pointers)
    print("Updated Data:", Data)
    return True
for i in range(6):
    ValueDeletion = int(input("Enter the value you want to delete:"))
    if RemoveNode(ValueDeletion):
        print("Value is found and is already deleted.")
    else:
        print("there is no node of that item. ")




# Data = [5,3,6,4,2,9]
# Pointers = [-1,0,1,2,3,4]
# StartPointer = 5
# HeapPointer = -1
# print(Pointers)
# print(Data)
# def Search(item):
#     global StartPointer, PreviousPointer
#     PreviousPointer = -1
#     SearchPointer = StartPointer
#     Found = False
#     while SearchPointer != -1 and Found == False:
#         if Data[SearchPointer] == item:
#             Found = True
#         else:
#             PreviousPointer = SearchPointer
#             SearchPointer = Pointers[SearchPointer]
#     return Found

# def RemoveNode(item):
#     global StartPointer, HeapPointer
#     if not Search(item):
#         print("Item not found.")
#         return False
#     else:
#         old
#         Data[CurrentPointer] = 0
#         temp = PreviousPointer
#         Pointers[PreviousPointer] = Pointers[CurrentPointer]   
#         Pointers[CurrentPointer] = HeapPointer
#         HeapPointer = CurrentPointer
#         StartPointer = PreviousPointer
#         if PreviousPointer == -1:
#             StartPointer = Pointers[CurrentPointer]
    
    
#     print("Updated Pointers:", Pointers)
#     print("Updated Data:", Data)
#     return True
# for i in range(3):
#     ValueDeletion = int(input("Enter the value you want to delete:"))
#     if RemoveNode(ValueDeletion):
#         print("Value is found and is already deleted.")
#     else:
#         print("there is no node of that item. ")