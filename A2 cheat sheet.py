# Stack(Push and Pop) and Queue(Enqueue,Dequeue)
def StackList():
    Stack = [10,20,30,40]
    maxStack = 5
    def Push(item):
        if len(Stack) < maxStack:
            Stack.append(item)
            print(f"Added {item}. Stack: {Stack}")
        else:
            print("Stack Overflow: The stack is full!")

    def Pop():
        nonlocal Stack
        if len(Stack) > 0:
            item = Stack.pop()
            print(f"The item Removed is {item} and the stack now is {Stack}")
        else:
            print("There is nothing to be removed")
    Push(30)
    Pop()
StackList()



def Queue ():
    Stack = [None] * 5
    MaxStack = 5
    StartPointer = -1
    EndPointer = 0 
    AmountinQueue = 0
    def QueueAdd(item):
        nonlocal AmountinQueue , Stack , StartPointer, MaxStack
        if AmountinQueue < MaxStack :
            if StartPointer < MaxStack - 1 :
                StartPointer += 1
                Stack[StartPointer] = item
            else:
                StartPointer = 0
                Stack[StartPointer] = item
            AmountinQueue += 1
            print(Stack)
        else:
            print(f"The Queue is full, {Stack}")
    def DeQueue():
        nonlocal AmountinQueue , Stack , StartPointer, MaxStack, EndPointer
        if AmountinQueue > 0 :
            item = Stack[EndPointer]
            Stack[EndPointer] = None
            if EndPointer < MaxStack -1 :
                EndPointer += 1
            else:
                EndPointer = 0
            AmountinQueue -= 1
            print(f"Removed {item}, {Stack}")
            return item
        else:
            print("Nothing to be removed")
Queue()









































# LinkedList in Array and OOP(class) for insert node and remove node and printing
LinkedList = [[None, -1] for _ in range(5)]
FirstNode = -1
FirstEmpty = 0
for i in range(4):
    LinkedList[i][1] = i + 1
LinkedList[4][1] = -1

def InsertNode(value):
    global FirstNode, FirstEmpty
    if FirstEmpty == -1: #check if it is full or not
        print("List Full")
        return
    NewNode = FirstEmpty #set temp for the first empty
    FirstEmpty = LinkedList[FirstEmpty][1] #change the next empty node 
    LinkedList[NewNode][0] = value
    LinkedList[NewNode][1] = FirstNode 
    FirstNode = NewNode # put the node as new node

def RemoveNode(value):
    global FirstNode
    Current = FirstNode
    Previous = -1
    while Current != -1:
        if LinkedList[Current][0] == value:
            if Previous == -1:
                FirstNode = LinkedList[Current][1]
            else:
                LinkedList[Previous][1] = LinkedList[Current][1]
            LinkedList[Current][1] = FirstEmpty
            FirstEmpty = Current
            return
        Previous = Current
        Current = LinkedList[Current][1]
    print("Value not found")

def PrintList():
    global FirstNode
    Current = FirstNode
    while Current != -1:
        print(LinkedList[Current][0])
        Current = LinkedList[Current][1]










class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def insert(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
    def remove(self, value):
        current = self.head
        previous = None
        while current is not None:
            if current.data == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return
            previous = current
            current = current.next
        print("Value not found")
    def display(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next



















# BinaryTree in Array and OOP when adding print(post order pre order)
BinaryTree = [[-1, None, -1] for _ in range(7)]
NumberNodes = 0
def InsertNode(NewValue):
    global NumberNodes
    if NumberNodes >= 7:
        print("Tree is full")
        return
    if NumberNodes == 0:
        BinaryTree[0][1] = NewValue
        NumberNodes += 1
        return

    CurrentPointer = 0
    while True:
        if NewValue < BinaryTree[CurrentPointer][1]:
            if BinaryTree[CurrentPointer][0] == -1:
                BinaryTree[CurrentPointer][0] = NumberNodes
                BinaryTree[NumberNodes][1] = NewValue
                NumberNodes += 1
                return
            CurrentPointer = BinaryTree[CurrentPointer][0]
        else:
            if BinaryTree[CurrentPointer][2] == -1:
                BinaryTree[CurrentPointer][2] = NumberNodes
                BinaryTree[NumberNodes][1] = NewValue
                NumberNodes += 1
                return
            CurrentPointer = BinaryTree[CurrentPointer][2]

def SearchNode(Value):
    SearchPointer = 0
    while SearchPointer != -1:
        if Value == BinaryTree[SearchPointer][1]:
            return SearchPointer
        elif Value < BinaryTree[SearchPointer][1]:
            SearchPointer = BinaryTree[SearchPointer][0]
        else:
            SearchPointer = BinaryTree[SearchPointer][2]
    return -1

def PreOrderRec(index):
    if index == -1:
        return
    print(BinaryTree[index][1], end=" ")
    PreOrderRec(BinaryTree[index][0])
    PreOrderRec(BinaryTree[index][2])


def InOrderRec(index):
    if index == -1:
        return
    InOrderRec(BinaryTree[index][0])
    print(BinaryTree[index][1], end=" ")
    InOrderRec(BinaryTree[index][2])


def PostOrderRec(index):
    if index == -1:
        return
    PostOrderRec(BinaryTree[index][0])
    PostOrderRec(BinaryTree[index][2])
    print(BinaryTree[index][1], end=" ")


# def PreOrderIter():
#     if NumberNodes == 0:
#         return
#     Stack = [0] * 20
#     Top = 0
#     Stack[Top] = 0   # root index
#     while Top >= 0:
#         index = Stack[Top]
#         Top -= 1     # simulate pop
#         print(BinaryTree[index][1], end=" ")
#         if BinaryTree[index][2] != -1: # Push right first
#             Top += 1
#             Stack[Top] = BinaryTree[index][2]
#         if BinaryTree[index][0] != -1: # Push left second
#             Top += 1
#             Stack[Top] = BinaryTree[index][0]


# def InOrderIter():
#     Stack = [0] * 20
#     Top = -1
#     Current = 0
#     while Top >= 0 or Current != -1:
#         # Go left
#         while Current != -1:
#             Top += 1
#             Stack[Top] = Current
#             Current = BinaryTree[Current][0]
#         # Simulate pop
#         Current = Stack[Top]
#         Top -= 1
#         print(BinaryTree[Current][1], end=" ")
#         # Go right
#         Current = BinaryTree[Current][2]


# def PostOrderIter():
#     if NumberNodes == 0:
#         return
#     Stack1 = [0] * 20
#     Stack2 = [0] * 20
#     Top1 = 0
#     Top2 = -1
#     Stack1[Top1] = 0   # root

#     while Top1 >= 0:
#         index = Stack1[Top1]
#         Top1 -= 1
#         Top2 += 1
#         Stack2[Top2] = index

#         if BinaryTree[index][0] != -1:
#             Top1 += 1
#             Stack1[Top1] = BinaryTree[index][0]

#         if BinaryTree[index][2] != -1:
#             Top1 += 1
#             Stack1[Top1] = BinaryTree[index][2]
#     # Print Stack2 (reverse order)
#     while Top2 >= 0:
#         print(BinaryTree[Stack2[Top2]][1], end=" ")
#         Top2 -= 1



class BinaryTree:
    def __init__(self, size):
        self.tree = [[-1, None, -1] for _ in range(size)]
        self.numberNodes = 0
        self.size = size
    # 🔹 Insert
    def insertNode(self, value):
        if self.numberNodes >= self.size:
            print("Tree is full")
            return
        # Insert root
        if self.numberNodes == 0:
            self.tree[0][1] = value
            self.numberNodes += 1
            return
        current = 0
        while True:
            if value < self.tree[current][1]:
                # Go left
                if self.tree[current][0] == -1:
                    self.tree[current][0] = self.numberNodes
                    self.tree[self.numberNodes][1] = value
                    self.numberNodes += 1
                    return
                current = self.tree[current][0]

            else:
                # Go right
                if self.tree[current][2] == -1:
                    self.tree[current][2] = self.numberNodes
                    self.tree[self.numberNodes][1] = value
                    self.numberNodes += 1
                    return
                current = self.tree[current][2]

    # 🔹 Search
    def searchNode(self, value):
        current = 0
        while current != -1:
            if value == self.tree[current][1]:
                return current
            elif value < self.tree[current][1]:
                current = self.tree[current][0]
            else:
                current = self.tree[current][2]
        return -1

    # 🔹 Pre-order
    def preOrder(self, index):
        if index == -1:
            return
        print(self.tree[index][1], end=" ")
        self.preOrder(self.tree[index][0])
        self.preOrder(self.tree[index][2])

    # 🔹 In-order
    def inOrder(self, index):
        if index == -1:
            return
        self.inOrder(self.tree[index][0])
        print(self.tree[index][1], end=" ")
        self.inOrder(self.tree[index][2])

    # 🔹 Post-order
    def postOrder(self, index):
        if index == -1:
            return
        self.postOrder(self.tree[index][0])
        self.postOrder(self.tree[index][2])
        print(self.tree[index][1], end=" ")




















# OOP (Getter,Setter,Encapsulation,Inheritance,Polymorphism)
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age   # private variable
    # Getter
    def getAge(self):
        return self.__age
    # Setter
    def setAge(self, value):
        if value >= 0:
            self.__age = value
        else:
            print("Invalid age")

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)   # using super()
        self.grade = grade

    # Polymorphism: overriding setter
    def setAge(self, value):
        if 5 <= value <= 18:   # different rule
            super().setAge(value)   # call parent setter
        else:
            print("Student age must be between 5 and 18")


# 🔹 Create Person instance
person1 = Person("A", 25)
# 🔹 Create Student instance
student1 = Student("J", 15, "A")

# 🔹 Call functions for Person
print("Person Age:", person1.getAge())
person1.setAge(30)
print("Updated Person Age:", person1.getAge())

# 🔹 Call functions for Student
print("Student Age:", student1.getAge())
student1.setAge(20)   # invalid for student
student1.setAge(16)   # valid
print("Updated Student Age:", student1.getAge())

















# Filehandling (Open File, Create File, Append File, WriteFile , Remove Data from file, Extraction of Data from file using split )

# Open existing file (read mode)
file = open("data.txt", "r")
# Create or overwrite file (write mode)
file = open("data.txt", "w")
file.write("1\n")
# Create if not exists (append mode)
file = open("data.txt", "a")
file.append("1\n")

file.close()

file = open("data.txt", "r")
for line in file:
    print(line)
file.close()

try:
    file = open("data.txt", "r")
    for line in file:
        line = line.strip()          # remove newline / spaces
        data = line.split(" ")       # split into fields
        name = data[0]
        age = data[1]
        grade = data[2]
        print(name, age, grade)
    file.close()
# File not found error
except FileNotFoundError:
    print("Error: File not found")
# General I/O error
except IOError:
    print("Error: Problem reading the file")


























# Bubble Sort, Linear Search, Binary Search , Insertion Sort
def BubbleSort(List):
    n = len(List) - 1
    sorted = False
    while not sorted:
        sorted = True
        for x in range(0, n):
            if List[x] > List[x+1]:
                List[x],List[x+1] = List[x+1],List[x]
    return List
UnsortedList = [1,3,5,7,9,10,2,4,6,8]
BubbleSort(UnsortedList)



def IterativeBinarySearch(List,item):
    BeginningIndex = 0
    EndingIndex = len(List) - 1

    while BeginningIndex <= EndingIndex :
        mid = BeginningIndex + (EndingIndex-BeginningIndex) // 2
        midval = SortedList[mid]
        if midval == item :
            return mid 
        elif item < midval:
            EndingIndex = mid - 1
        else: 
            BeginningIndex = mid + 1
    return None
SortedList = [1,2,3,4,5,6,7,8,9,10]
print(IterativeBinarySearch(SortedList,7))



def RecursiveBinarySearch(arr, target, left, right):
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return RecursiveBinarySearch(arr, target, left, mid - 1)
    else:
        return RecursiveBinarySearch(arr, target, mid + 1, right)
    



def InsertionSort():
    list =[3,5,2,8,9,1]
    for i in range(1, len(list)):
        j = i-1
        key = list[i]
        while j>= 0 and key <list[j]:
            list[j+1] =list[j]
            j -= 1
        list[j+1]= key
    return list
print(InsertionSort())



def IterativeLinearSearch(List, item):
    for i in range(len(List)):
        if List[i] == item:
            return i 
    return None  
print(IterativeLinearSearch([1,3,5,7,9,10,2,4,6,8], 7))



def RecursiveLinearSearch(List, item, index):
    if index >= len(List):
        return None
    if List[index] == item:
        return index
    return RecursiveLinearSearch(List, item, index + 1)
print(RecursiveLinearSearch([1,3,5,7,9,10,2,4,6,8], 7,0))



