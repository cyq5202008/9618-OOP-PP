LinkedList = [[-1, -1] for i in range(20)]

FirstEmpty = 0
FirstNode = -1

for i in range(20):
    LinkedList[i][0] = -1  
    if i < 19:
        LinkedList[i][1] = i + 1 
    else:
        LinkedList[i][1] = -1  

def InsertData():
    global LinkedList, FirstEmpty, FirstNode
    for count in range(5):
        Data = int(input("Enter a positive integer: "))
        if FirstEmpty == -1:
            print("Linked list is full")
            return
        NewNode = FirstEmpty
        FirstEmpty = LinkedList[FirstEmpty][1]
        LinkedList[NewNode][0] = Data
        LinkedList[NewNode][1] = FirstNode
        FirstNode = NewNode


def OutputLinkedList():
    global LinkedList, FirstEmpty, FirstNode
    SearchNode = FirstNode
    while SearchNode != -1:
        print(LinkedList[SearchNode][0])
        SearchNode = LinkedList[SearchNode][1]
    
InsertData()
OutputLinkedList()

def RemoveData(DataItem):
    global LinkedList, FirstEmpty, FirstNode
    SearchPointer = FirstNode
    PreviousPointer = -1
    Found = False
    while SearchPointer != -1 and Found == False:
        if LinkedList[SearchPointer][0] == DataItem:
            Found = True
        else:
            PreviousPointer = SearchPointer
            SearchPointer = LinkedList[SearchPointer][1]
    if Found == False:
        print("Item not found")
        return



    if PreviousPointer == -1:
        FirstNode = LinkedList[SearchPointer][1]
    else:
        LinkedList[PreviousPointer][1] = LinkedList[SearchPointer][1]
        
    LinkedList[SearchPointer][1] = FirstEmpty
    LinkedList[SearchPointer][0] = -1
    FirstEmpty = SearchPointer
RemoveData(5)
print("After")
OutputLinkedList()