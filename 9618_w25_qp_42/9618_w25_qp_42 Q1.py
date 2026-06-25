class Bird():
    def __init__(self, pSpecies, pDistancePerHour):
        self.__DistancePerHour = pDistancePerHour #real
        self.__Species = pSpecies #string
        self.__XPosition = 500.0 #real
        self.__YPosition = 500.0 #real
    def GetPosition(self):
        return "X= " ,self.__XPosition ,"Y =" , self.__YPosition
    def GetSpecies(self):
        return self.__Species
    def Move(self, Direction, Flytime):
        if Direction == "E":
            self.__XPosition +=  (self.__DistancePerHour/60)*Flytime
        elif Direction == "W":
            self.__XPosition -=  (self.__DistancePerHour/60)*Flytime
        elif Direction == "N":
            self.__YPosition +=  (self.__DistancePerHour/60)*Flytime
        elif Direction == "S":
            self.__YPosition -=  (self.__DistancePerHour/60)*Flytime

#b
Bird1 = Bird("Cockatiel", 71.0)
Bird2 = Bird("Macaw", 56.0)

#c
print("Bird 1:", Bird1.GetSpecies())
print(Bird1.GetPosition())
print("Bird 2:", Bird1.GetSpecies())
print(Bird2.GetPosition())

Flag = False
while Flag == False:
    Choose = int(input("Enter Which Bird you want to move: "))
    if Choose == 1 or Choose == 2:
        Flag = True
 
Flag = False
while Flag == False:
    Direction = input("Pick The Direction You want to move the bird (N/E/S/W): ")
    if Direction == "W" or Direction == "N" or Direction == "S" or Direction == "E":
        Flag = True

TimeFlone = int(input("Enter the time taken when the bird fly: "))


if Choose == 1:
    Bird1.Move(Direction,TimeFlone)
    print("Bird 1:", Bird1.GetSpecies())
    print(Bird1.GetPosition())
elif Choose == 2:
    Bird2.Move(Direction,TimeFlone)
    print("Bird 2:", Bird2.GetSpecies())
    print(Bird2.GetPosition())