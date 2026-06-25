#a
class Node():
    def __init__(self,pNodeData):
        self.__NodeData = pNodeData #integer
        self.__LeftNode = None #node
        self.__RightNode = None #node
    def GetLeft(self):
        return self.__LeftNode
    def GetRight(self):
        return self.__RightNode
    def GetNode (self):
        return self.__NodeData
    def SetLeft(self, NewNode):
        self.__LeftNode = NewNode
    def SetRight(self, NewNode):
        self.__RightNode = NewNode
    
#b
Node1 = Node(10)
Node2 = Node(20)
Node3 = Node(5)
Node4 = Node(15)
Node5 = Node(7)

#c
class Tree():
    def __init__ (self,pFirstNode):
        self.__FirstNode = pFirstNode #node
    def GetRootNode(self):
        return self.__FirstNode
    def Insert(self ,NewNode):
        CurrentNode = self.__FirstNode
        Placed = False
        while not Placed:
            if NewNode.GetNode() < CurrentNode.GetNode():
                if CurrentNode.GetLeft() == None:
                    CurrentNode.SetLeft(NewNode)   
                    Placed = True 
                else: 
                    CurrentNode = CurrentNode.GetLeft()
            else: 
                if CurrentNode.GetRight() == None:  
                    CurrentNode.SetRight(NewNode)  
                    Placed = True
                else: 
                    CurrentNode = CurrentNode.GetRight() 
        return True

#d
def OutputInOrder(NodeObject):
    if NodeObject.GetLeft() != None:
        OutputInOrder(NodeObject.GetLeft())
    print(NodeObject.GetNode())
    if NodeObject.GetRight() != None:
        OutputInOrder(NodeObject.GetRight())

Tree1 = Tree(Node1)
Tree1.Insert(Node2)
Tree1.Insert(Node3)
Tree1.Insert(Node4)
Tree1.Insert(Node5)
OutputInOrder(Node1)