class Node():
    def __init__(self, pTheData):
        self.__TheData = pTheData
        self.__NextNode = None

    def GetData(self):
        return self.__TheData

    def GetNextNode(self):
        return self.__NextNode

    def SetNextNode(self, Node):
        self.__NextNode = Node


class LinkedList():
    def __init__(self):
        self.__HeadNode = None

    def InsertNode(self, NodeData):
        NewNode = Node(NodeData)
        NewNode.SetNextNode(self.__HeadNode)
        self.__HeadNode = NewNode

    def Traverse(self):
        ReturnValue = ""
        CurrentNode = self.__HeadNode
        while(CurrentNode != None):
            ReturnValue += str(CurrentNode.GetData()) + " "
            CurrentNode = CurrentNode.GetNextNode()
        return ReturnValue

    def RemoveNode(self, Int):
        if self.__HeadNode == None:
            return False

        if self.__HeadNode.GetData() == Int:
            self.__HeadNode = self.__HeadNode.GetNextNode()
            return True

        CurrentNode = self.__HeadNode
        while CurrentNode.GetNextNode() != None:
            if CurrentNode.GetNextNode().GetData() == Int:
                CurrentNode.SetNextNode(
                    CurrentNode.GetNextNode().GetNextNode()
                )
                return True
            CurrentNode = CurrentNode.GetNextNode()

        return False


MyList = LinkedList()

MyList.InsertNode(10)
MyList.InsertNode(20)
MyList.InsertNode(30)
MyList.InsertNode(40)
MyList.InsertNode(50)

print(MyList.Traverse())   # 50 40 30 20 10

MyList.RemoveNode(30)

print(MyList.Traverse())   # 50 40 20 10