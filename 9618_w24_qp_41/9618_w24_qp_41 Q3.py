#a
# LinkedList = [] #Declare 2D Array LinkList Global
FirstEmpty = 0 #Index of element Node
FirstNode = -1 #Node

LinkedList = [[-1, y+1] for y in range(19)]
# for x in range(0, 20): 
#     LinkedList.append([-1, x + 1]) 
LinkedList[19][1] = -1

for i in range(len(LinkedList)):
    print(i, LinkedList[i])

#b
def InsertData ():
    global FirstEmpty , FirstNode , LinkedList
    for i in range(5):
        if FirstEmpty != -1:
            ValueAddNode = int(input("Please enter the Value to be added to the link list"))
            NextNode = LinkedList[FirstEmpty][1]
            LinkedList[FirstEmpty][0] = ValueAddNode
            LinkedList[FirstEmpty][1] = FirstNode
            FirstNode = FirstEmpty
            FirstEmpty = NextNode

#ci
def OutputLinkedList():
    global LinkedList, FirstNode , FirstEmpty 
    CurrentPointer = FirstNode 
    while CurrentPointer != -1: 
        print(LinkedList[CurrentPointer][0]) 
        CurrentPointer = LinkedList[CurrentPointer][1] 
        
#cii
InsertData()
OutputLinkedList()

#di
def RemoveData(item):
    global LinkedList, FirstNode , FirstEmpty 
    SearchPointer = FirstNode
    PreviousPointer = -1
    Found = False
    while SearchPointer != -1 and Found == False:
        if LinkedList[SearchPointer][0] == item:
            Found = True
        else:
            PreviousPointer = SearchPointer
            SearchPointer = LinkedList[SearchPointer][1]
    LinkedList[SearchPointer][0] = -1
    TempPointer = LinkedList[SearchPointer][1]
    LinkedList[PreviousPointer][1] = FirstEmpty
    FirstEmpty = SearchPointer
    if PreviousPointer == -1:
        FirstNode = TempPointer
    else:
        LinkedList[PreviousPointer][1]= TempPointer

#dii
RemoveData(5)
print("After")
OutputLinkedList()


