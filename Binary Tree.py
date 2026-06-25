# BinaryTree = [[-1,-1,-1] for x  in range(7)]

# BinaryTree[0]= [1,9,2]
# BinaryTree[1]= [3,7,4]
# BinaryTree[2]= [5,12,6]
# BinaryTree[3]= [-1,5,-1]
# BinaryTree[4]= [-1,8,-1]
# BinaryTree[5]= [-1,10,-1]
# BinaryTree[6]= [-1,14,-1]

# print (BinaryTree)
# LeftPointer = -1
# RightPointer = -1




# BinaryTree = [[-1,-1,-1] for x  in range(7)]
# NumberNodes = 0
# def InsertNode(NewValue):
#     global NumberNodes
#     if NumberNodes >= 7:
#         print("The tree is full")
#         return False
#     if NumberNodes == 0:
#         BinaryTree[0][1] = NewValue 
#         NumberNodes += 1
#         return True

#     CurrentPointer = 0
#     Placed = False    
#     while not Placed :
#         if NewValue < BinaryTree[CurrentPointer][1]:
#             if BinaryTree[CurrentPointer][0] == -1:
#                 BinaryTree[CurrentPointer][0] = NumberNodes
#                 BinaryTree[NumberNodes][1] = NewValue
#                 Placed = True
#             else:
#                 CurrentPointer = BinaryTree[CurrentPointer][0]
#         else:
#             if BinaryTree[CurrentPointer][2] == -1:
#                 BinaryTree[CurrentPointer][2] = NumberNodes
#                 BinaryTree[NumberNodes][1] = NewValue
#                 Placed = True
#             else:
#                 CurrentPointer = BinaryTree[CurrentPointer][2]
#     NumberNodes += 1

# InsertNode(9)
# InsertNode(7)
# InsertNode(12)
# InsertNode(5)
# InsertNode(8)
# InsertNode(10)
# InsertNode(14)
# print(BinaryTree)


# def SearchNode(Value):
#     global NumberNodes
#     SearchPointer = 0
#     Found = False
#     while not Found and SearchPointer != -1:
#         if Value == BinaryTree[SearchPointer][1]:
#             return SearchPointer
#         if Value < BinaryTree[SearchPointer][1]:
#             SearchPointer = BinaryTree[SearchPointer][0]
#         else:
#             SearchPointer = BinaryTree[SearchPointer][2]
#     if SearchPointer == -1:
#         return -1

# if SearchNode(5) != -1:
#     print("Found")
# else: 
#     print("Not Found")

































































class node ():
    def __init__ (self, pData):
        self.LeftPointer = -1
        self.Data= pData
        self.RightPointer = -1

BinaryTree = [node(-1) for i in range(10)]
RootPointer = -1
HeapPointer = 0

for i in range (10):
    BinaryTree[i].LeftPointer = i + 1
BinaryTree[9].LeftPointer = -1

def InsertNode(NewValue):
    global HeapPointer
    global RootPointer
    if HeapPointer == -1:
        print("The tree is full")

    Newnode = HeapPointer
    HeapPointer = BinaryTree[HeapPointer].LeftPointer

    if RootPointer == -1:
        RootPointer = Newnode
        BinaryTree[Newnode].Data = NewValue
        BinaryTree[Newnode].LeftPointer = -1
        BinaryTree[Newnode].RightPointer = -1

    else:
        CurrentPointer = RootPointer
        while CurrentPointer != -1:
            OldPointer = CurrentPointer
            if NewValue < BinaryTree[CurrentPointer].Data:
                leftb = True
                CurrentPointer =  BinaryTree[CurrentPointer].LeftPointer
       
            elif NewValue > BinaryTree[CurrentPointer].Data:
                leftb = False
                CurrentPointer = BinaryTree[CurrentPointer].RightPointer

        if leftb == True:
            BinaryTree[OldPointer].LeftPointer = Newnode
        else:
            BinaryTree[OldPointer].RightPointer = Newnode
                
        BinaryTree[Newnode].Data = NewValue
        BinaryTree[Newnode].LeftPointer = -1
        BinaryTree[Newnode].RightPointer = -1


InsertNode(9)
InsertNode(7)
InsertNode(12)
InsertNode(5)
InsertNode(8)
InsertNode(14)
for i in range (9):
    print(BinaryTree[i].LeftPointer, BinaryTree[i].Data ,BinaryTree[i].RightPointer)





# class BinaryTree ():
#     def __init__ (self, pLeft, pData, pRight):
#         self.LeftPointer = pLeft
#         self.Data= pData
#         self.Right = pRight

# Tree = [BinaryTree(1, 9, 2), BinaryTree(3, 7, 4), BinaryTree(5, 12, 6), BinaryTree(-1, 5, -1), BinaryTree(-1, 8, -1), BinaryTree(-1, 10, -1), BinaryTree(-1, 14, -1)]
# print(Tree)
# class BinaryTree ():
#     def __init__ (self, pData):
#         self.LeftPointer = -1
#         self.Data= pData
#         self.Right = -1
