ArrayNodes = [[-1,-1,-1]for i in range(20)] #DECLARE ArrayNodes : ARRAY[0:19, 0:2] OF INTEGE

FreeNode = -1
RootPointer = 0
ArrayNodes[0] = [1,20,5]
ArrayNodes[1] = [2,15,-1]
ArrayNodes[2] = [-1,3,3]
ArrayNodes[3] = [-1,9,4]
ArrayNodes[4] = [-1,10,-1]
ArrayNodes[5] = [-1,58,-1]
ArrayNodes[6] = [-1,-1,-1]

def SearchValue(Root,ValueToFind):
    if Root == -1:
        return -1
    else:
        if ArrayNodes[Root][1] == ValueToFind:
            return Root
        else:
            if ArrayNodes[Root][1] == -1:
                return -1
    if ArrayNodes[Root][1] > ValueToFind:
        return SearchValue(ArrayNodes[Root][0], ValueToFind)
    if ArrayNodes[Root][1] < ValueToFind:
        return SearchValue(ArrayNodes[Root][2], ValueToFind)
    
def PostOrder(Root):
    if ArrayNodes[Root][0] != -1:
        PostOrder(ArrayNodes[Root][0])
    print(ArrayNodes[Root][1])
    if ArrayNodes[Root][2] != -1:
        PostOrder(ArrayNodes[Root][2])

Value = SearchValue(RootPointer, 15)
if Value != -1:
    print("The Value 15 is found in", Value)
else:
    print("Not Found")
    
PostOrder(RootPointer)
    