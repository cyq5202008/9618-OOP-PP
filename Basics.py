# def BubbleSort(List):
#     n = len(List)
#     for i in range(n):
#         for x in range(0, n - i - 1):
#             if List[x] > List[x+1]:
#                 temp = List[x]
#                 List[x] = List[x+1]
#                 List[x+1] = temp
#     for i in range (len(List)):
#         print(List[i])
   

# def bubble(List):
#     n = len(List) - 1
#     sorted = False
#     while not sorted:
#         sorted = True
#         for x in range(0, n):
#             if List[x] > List[x+1]:
#                 List[x],List[x+1] = List[x+1],List[x]
#     return List
# UnsortedList = [1,3,5,7,9,10,2,4,6,8]
# bubble(UnsortedList)
# BubbleSort(UnsortedList)
  

# def BinarySearch(List,item):
#     BeginningIndex = 0
#     EndingIndex = len(List) - 1

#     while BeginningIndex <= EndingIndex :
#         mid = BeginningIndex + (EndingIndex-BeginningIndex) // 2
#         midval = SortedList[mid]
#         if midval == item :
#             return mid 
#         elif item < midval:
#             EndingIndex = mid - 1
#         else: 
#             BeginningIndex = mid + 1
#     return None

# SortedList = [1,2,3,4,5,6,7,8,9,10]
# item1 = 7
# print(BinarySearch(SortedList,item1))


# def SelectionSort(List):
#     n = len(List) 
#     swap = False
#     for i in range (0, n):
#         minval = i
#         for j in range (i+1,n):
#             if List[j] < List[minval]:
#                 minval = j
#         if minval != i:
#             List[minval],List[i] = List[i],List[minval]
#     return List
# print(SelectionSort([1,4,5,6,7,6,4,3,2,43,5]))



# def InsertionSort(List):
#     n = range(1,len(List))
#     for i in n:
#         key = List[i]
#         while List[i]< key and i > 0:
#             List[i],List[i-1] = List[i-1],List[i]
#             i -= 1
#     return List  
# print(InsertionSort([1,2,3,4,9,23,34,5,6,7,8,5,3,2]))

# def InsertionSort():
#     list =[3,5,2,8,9,1]
#     for i in range(1, len(list)):
#         j = i-1
#         key = list[i]
#         while j>= 0 and key <list[j]:
#             list[j+1] =list[j]
#             j -= 1
#         list[j+1]= key
#     return list
# print(InsertionSort())

# def StackList():
#     Stack = [10,20,30,40]
#     StartPointer = 0
#     # TailPointer = 0
#     maxStack = 5
#     def push(item):
#         if len(Stack) < maxStack:
#             Stack.append(item)
#             print(f"Added {item}. Stack: {Stack}")
#         else:
#             print("Stack Overflow: The stack is full!")
#     def Remove():
#         nonlocal Stack
#         if len(Stack) > 0:
#             item = Stack.pop()
#             print(f"The item Removed is {item} and the stack now is {Stack}")
#         else:
#             print("There is nothing to be removed")
#     push(30)
#     Remove()
# StackList()


# def StackList():
#     Stack = [10,20,30,40]

#     maxStack = 5
#     def push(item):
#         if len(Stack) < maxStack:
#             Stack.append(item)
#             print(f"Added {item}. Stack: {Stack}")
#         else:
#             print("Stack Overflow: The stack is full!")

#     def Remove():
#         nonlocal Stack
#         if len(Stack) > 0:
#             item = Stack.pop()
#             print(f"The item Removed is {item} and the stack now is {Stack}")
#         else:
#             print("There is nothing to be removed")
#     push(30)
#     Remove()
#     push(10)
#     push(120)
#     Remove()
#     Remove()
#     Remove()
#     Remove()
#     Remove()
#     Remove()
# StackList()


# ItemStack = [0]*3
# MaxStack = 3 
# BasePointer = 0
# TopPointer = 0
# def Push(item):
#     global BasePointer,TopPointer,MaxStack,ItemStack
#     if TopPointer < MaxStack:
#         ItemStack[TopPointer] = item
#         print(item,"is added to the stack")
#         print(ItemStack)
#         TopPointer += 1
#         if TopPointer > 2:
#             TopPointer = 2
#     else:
#         print("Stack is full")
# Push(10)
# Push(20)
# Push(30)
# Push(30)
# def Pop():
#     global BasePointer,TopPointer,ItemStack
#     if TopPointer >= BasePointer:
#         item = ItemStack[TopPointer]
#         ItemStack[TopPointer] = 0
#         print(ItemStack)
#         print("item removed is ",item)
#         TopPointer -= 1
#         if TopPointer < 0:
#             TopPointer = 0
#     else:
#         print("Stack is empty")
# Pop()
# Pop()
# Pop()
# Pop()


# def Queue ():
#     Stack = [None] * 5
#     MaxStack = 5
#     StartPointer = -1
#     EndPointer = 0 
#     AmountinQueue = 0
    
#     def QueueAdd(item):
#         nonlocal AmountinQueue , Stack , StartPointer, MaxStack
#         if AmountinQueue < MaxStack :
#             if StartPointer < MaxStack - 1 :
#                 StartPointer += 1
#                 Stack[StartPointer] = item
#             else:
#                 StartPointer = 0
#                 Stack[StartPointer] = item
#             AmountinQueue += 1
#             print(Stack)

#         else:
#             print(f"The Queue is full, {Stack}")
#     def DeQueue():
#         nonlocal AmountinQueue , Stack , StartPointer, MaxStack, EndPointer
#         if AmountinQueue > 0 :
#             item = Stack[EndPointer]
#             Stack[EndPointer] = None
#             if EndPointer < MaxStack -1 :
#                 EndPointer += 1
#             else:
#                 EndPointer = 0
#             AmountinQueue -= 1
#             print(f"Removed {item}, {Stack}")
#             return item
#         else:
#             print("Nothing to be removed")
#     QueueAdd(10)
#     QueueAdd(20)
#     QueueAdd(30)
#     QueueAdd(40)
#     QueueAdd(50)
#     DeQueue()
#     DeQueue()
#     QueueAdd(10)
# Queue()


# Stack = [0] * 5
# MaxStack = 5    
# StartPointer = -1
# EndPointer = 0 
# AmountinQueue = 0
    
# def EnQueue(item):
#         global AmountinQueue , Stack , StartPointer, MaxStack
#         if AmountinQueue < MaxStack :
#             if StartPointer < MaxStack - 1 :
#                 StartPointer += 1
#                 Stack[StartPointer] = item
#             else:
#                 StartPointer = 0
#                 Stack[StartPointer] = item
#             AmountinQueue += 1
#             print(Stack)
#         else:
#             print(f"The Queue is full, {Stack}")
# def DeQueue():
#         global AmountinQueue , Stack , StartPointer, MaxStack, EndPointer
#         if AmountinQueue > 0 :
#             item = Stack[EndPointer]
#             Stack[EndPointer] = 0
#             if EndPointer < MaxStack -1 :
#                 EndPointer += 1
#             else:
#                 EndPointer = 0
#             AmountinQueue -= 1
#             print(f"Removed {item}, {Stack}")
#             return item
#         else:
#             print("Nothing to be removed")
# EnQueue(10)
# EnQueue(20)
# EnQueue(30)
# EnQueue(40)
# EnQueue(50)
# EnQueue(60)
# DeQueue()
# DeQueue()
# EnQueue(10)
# EnQueue(10)
# EnQueue(10)


