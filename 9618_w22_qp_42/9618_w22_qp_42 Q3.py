Queue = [None]*100
HeadPointer = -1
TailPointer = 0


def Enqueue(pint): 
    global Queue,HeadPointer,TailPointer 
    if TailPointer < 100: 
      if HeadPointer == -1: 
        HeadPointer = 0
      Queue[TailPointer] = pint 
      TailPointer +=  1 
      return True 
    return False 

Success = False 
for Count in range(1, 21): 
    Success = Enqueue(Count) 
if Success == False: 
  print("Unsuccessful") 
else: 
  print("Successful")

def RecursiveOutput(Start):
    global Queue,HeadPointer,TailPointer 
    if Start == 0:
       return Queue[Start]
    else:
       return RecursiveOutput(Start-1) + Queue[Start]


print(RecursiveOutput(TailPointer - 1))