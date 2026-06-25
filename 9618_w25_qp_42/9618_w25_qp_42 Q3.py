TreeArray = [[-1,-1,-1] for i in range (50)] #declare 2d array 
# LeftPointer = -1
# RightPointer =-1
RootPointer = -1
FreeNode = 0


def AddNode(NewNode):
    global RootPointer, FreeNode, TreeArray
    if RootPointer == -1:
        RootPointer = FreeNode
        TreeArray[FreeNode][1]= NewNode
        FreeNode +=1
    else:
        Placed = False
        SearchPointer = RootPointer
        while Placed == False:
            if TreeArray[SearchPointer][1] < NewNode:
                if TreeArray[SearchPointer][2] == -1:
                    TreeArray[SearchPointer][2] = FreeNode
                    TreeArray[FreeNode][1]= NewNode
                    FreeNode += 1
                    Placed= True
                else:
                    SearchPointer = TreeArray[SearchPointer][2]
            else:
                if TreeArray[SearchPointer][0] == -1:
                    TreeArray[SearchPointer][0] = FreeNode
                    TreeArray[FreeNode][1]= NewNode
                    FreeNode += 1
                    Placed= True
                else:
                    SearchPointer = TreeArray[SearchPointer][0]
                            

try:
    file = open("C:/Users/IT12/OneDrive/Documents/9618/TreeData.txt",'r')
    line = file.readline().strip()
    while line != "":
        value = int(line)
        AddNode(value)
        line = file.readline().strip()
    file.close()
except FileNotFoundError as e:
    print("File Not Found", e)
except IOError as e:
    print("File Not Found", e)

def WriteAllToFile():
    try:
        file = open("C:/Users/IT12/OneDrive/Documents/9618/Tree.txt",'w')
        for i in range (50):
            line = str(TreeArray[i][0]) + "," + str(TreeArray[i][1]) + "," + str(TreeArray[i][2])
            file.write(line +"\n")
        file.close()
    except FileNotFoundError as e:
        print("File Not Found", e)
    except IOError as e:
        print("File Not Found", e)


WriteAllToFile()
            


