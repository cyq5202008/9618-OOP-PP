Jobs = [] #declare 2d array for jobs
NumberOfJobs = None #declare number of jobs

def Initialise():
    global Jobs, NumberOfJobs
    NumberOfJobs = 0
    for i in range (100):
        Jobs.append([-1,-1])


def AddJob(pJobNumber,pPriority):
    global Jobs , NumberOfJobs
    i = 0
    Placed = False
    while i < len(Jobs) and Placed == False:
        if Jobs[i][0] == -1 and Jobs[i][1] == -1:
            Jobs[i][0] = pJobNumber
            Jobs[i][1] = pPriority
            Placed = True
            print("Added")
            NumberOfJobs += 1
        else: 
            i += 1
    
    if Placed == False:
        print("Not Added")

Initialise()
AddJob(12,10)
AddJob(526,9)
AddJob(33,8)
AddJob(12,9)
AddJob(78,1)

def InsertionSort():
    global Jobs, NumberOfJobs
    for i in range(1, NumberOfJobs):
        CurrentJob = Jobs[i]
        j = i - 1
        while j >= 0 and Jobs[j][1] > CurrentJob[1]:
            Jobs[j + 1] = Jobs[j]
            j -= 1
        Jobs[j + 1] = CurrentJob
 
def PrintArray(): 
  global Jobs , NumberOfJobs 
  for x in range(0, NumberOfJobs): 
    print(str(Jobs[x][0]), " priority ", str(Jobs[x][1]))

InsertionSort()
PrintArray()