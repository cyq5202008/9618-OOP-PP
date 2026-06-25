ArrayNodes = [[None,None,None] for i in range(20)]
RootPointer = -1
FreeNode = 0

def AddNode(pArrayNodes,pRootPointer,pFreeNode):
    global ArrayNodes , RootPointer , FreeNode
    NodeData = int(input("Please enter a Value to add into the Array: "))
    if FreeNode <= 19:
        pArrayNodes[pFreeNode][0] = -1
        pArrayNodes[pFreeNode][1] = NodeData
        pArrayNodes[pFreeNode][2] = -1
        if pRootPointer == -1:
            pRootPointer = 0
        else:
            Placed = False
            CurrentNode = pRootPointer
            while Placed == False:
                if NodeData < pArrayNodes[CurrentNode][1]:
                    if pArrayNodes[CurrentNode][0] == -1:
                        pArrayNodes[CurrentNode][0] = pFreeNode
                        Placed = True
                    else:
                        CurrentNode = pArrayNodes[CurrentNode][0]
                else:
                    if pArrayNodes[CurrentNode][2] == -1:
                        pArrayNodes[CurrentNode][2] = FreeNode
                        Placed = True
                    else:
                        CurrentNode = pArrayNodes[CurrentNode][2]
        pFreeNode = pFreeNode + 1
    else:
        print("Tree is Full")
    ArrayNodes = pArrayNodes
    RootPointer = pRootPointer
    FreeNode = pFreeNode

def PrintAll():
    for i in range (len(ArrayNodes)):
        print(str(ArrayNodes[i][0]), " ", str(ArrayNodes[i][1]), " " , str(ArrayNodes[i][2]))

for i in range(10):
    AddNode(ArrayNodes,RootPointer,FreeNode)
PrintAll()



def InOrder(ArrayNodes, RootNode): 
    if ArrayNodes[RootNode][0] != -1: 
        InOrder(ArrayNodes, ArrayNodes[RootNode][0]) 
    print(str(ArrayNodes[RootNode][1])) 
    if ArrayNodes[RootNode][2] != -1: 
        InOrder(ArrayNodes, ArrayNodes[RootNode][2]) 

InOrder()