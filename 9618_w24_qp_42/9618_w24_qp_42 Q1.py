#ai
class EventItem():
    def __init__ (self,pEventName,pType,pDifficulty):
        self.__EventName = pEventName #String
        self.__Type = pType #String
        self.__Difficulty = pDifficulty #Integer
    #aii
    def GetName(self):
        return self.__EventName
    def GetDifficulty(self):
        return self.__Difficulty
    def GetEventType(self):
        return self.__Type

#bi 
Group = [] #Declare array of type event,5 spaces
#bii
Group.append(EventItem("Bridge", "jump", 3)) 
Group.append(EventItem("Water wade", "swim", 4)) 
Group.append(EventItem("100 mile run", "run", 5)) 
Group.append(EventItem("Gridlock", "drive", 2)) 
Group.append(EventItem("Wall on wall", "jump", 4)) 

#c

class Character ():
    def __init__(self,pCharacterName,pJump,pSwim,pRun,pDrive):
        self.__CharacterName = pCharacterName #String
        self.__Jump = pJump #Integer
        self.__Swim = pSwim #Integer
        self.__Run = pRun #Integer
        self.__Drive = pDrive #Integer
    def GetName(self):
        return self.__CharacterName
    #di    
    def CalculateScore(self, TypeOfEvent, Difficulty):
        if TypeOfEvent == "jump" :
            SkillInEvent = self.__Jump
        elif TypeOfEvent == "swim" :
            SkillInEvent = self.__Swim
        elif TypeOfEvent == "run" :
            SkillInEvent = self.__Run
        elif TypeOfEvent == "drive" :
            SkillInEvent = self.__Drive
        else:
            return 0
        
        if int(SkillInEvent) >= int(Difficulty):
            PrecentageOfSucess = 100
        else:
            if int(Difficulty) - int(SkillInEvent) == 4:
                PrecentageOfSucess = 20
            if int(Difficulty) - int(SkillInEvent) == 3:
                PrecentageOfSucess = 40
            if int(Difficulty) - int(SkillInEvent) == 2:
                PrecentageOfSucess = 60
            if int(Difficulty) - int(SkillInEvent) == 1:
                PrecentageOfSucess = 80
        
        return PrecentageOfSucess

#ei
P1 = Character("Tarz", 5, 3, 5, 1) 
P2 = Character("Geni", 2, 2, 3, 4) 

#eii
P1Points = 0 
P2Points = 0 
for x in range(0, 5): 
    P1EventScore = P1.CalculateScore(Group[x].GetEventType(), Group[x].GetDifficulty()) 
    P2EventScore = P2.CalculateScore(Group[x].GetEventType(), Group[x].GetDifficulty()) 
    if P1EventScore > P2EventScore: 
        P1Points += 1 
        print(P1.GetName(), "win this event") 
    elif P2EventScore > P1EventScore: 
        P2Points +=  1 
        print(P2.GetName(), "win this event") 
    else: 
        print("This event is a draw") 
 
if P1Points > P2Points: 
    print(P1.GetName(), "you won with", P1Points) 
elif P2Points> P1Points: 
    print(P2.GetName(), "you won with", P2Points) 
else: 
    print("It's a draw")

        
