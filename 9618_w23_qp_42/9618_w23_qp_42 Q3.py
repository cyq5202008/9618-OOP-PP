class Character():
    def __init__ (self,pCharacterName , pDateOfBirth, pIntelligence, pSpeed):
        self.__CharacterName = pCharacterName #String
        self.__DateOfBirth = pDateOfBirth #Date in a list
        self.__Intelligence = pIntelligence #Real
        self.__Speed = pSpeed #Integer
    def SetIntelligence(self, IntelligenceValue):
        self.__Intelligence = IntelligenceValue
    def GetIntelligence(self):
        return self.__Intelligence
    def GetName(self):
        return self.__CharacterName
    def Learn(self):
        self.__Intelligence = self.__Intelligence * 1.1
        return self.__Intelligence
    def ReturnAge(self):
        return 2023 - self.__DateOfBirth[2]
    
#b
FirstCharacter = Character("Royal", [1,1,2019], 70, 30)
FirstCharacter.Learn()
print("The Name of the Character is", FirstCharacter.GetName())
print("The Age of the Character is", FirstCharacter.ReturnAge())
print("The Intelligence of the Character is", FirstCharacter.GetIntelligence())

#c
class MagicCharacter(Character):
    def __init__(self, pCharacterName, pDateOfBirth, pIntelligence, pSpeed, pElement): 
        super().__init__(pCharacterName, pDateOfBirth, pIntelligence, pSpeed) 
        self.__Element = pElement  # String

    def Learn(self):
        if self.__Element == "fire" or self.__Element == "water":
            NewValue = self.GetIntelligence() * 1.2
        elif self.__Element == "earth":
            NewValue = self.GetIntelligence() * 1.3
        else:
            NewValue = self.GetIntelligence() * 1.1

        self.SetIntelligence(NewValue)

#di
FirstMagic = MagicCharacter("Light", [3,3,2018] , 75, 22 , "fire")
FirstMagic.Learn()
print("The Name of the Character is", FirstMagic.GetName())
print("The Age of the Character is", FirstMagic.ReturnAge())
print("The Intelligence of the Character is", FirstMagic.GetIntelligence())


