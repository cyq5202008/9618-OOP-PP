def IterativeVowels(Value):
    Total = 0
    LengthString = len(Value)
    for x in range (0, LengthString):
        FirstCharacter = Value[0:1]
        if FirstCharacter == "a" or FirstCharacter == "e" or FirstCharacter == "u" or FirstCharacter == "i" or FirstCharacter == "o":
            Total += 1
        Value = Value[1:]
    return Total

print(IterativeVowels("house"))

def RecursiveVowels(Value):
    if Value == "":
        return 0
    else: 
        FirstCharacter = Value[0:1]
        if FirstCharacter == "a" or FirstCharacter == "e" or FirstCharacter == "u" or FirstCharacter == "i" or FirstCharacter == "o":
            return RecursiveVowels(Value[1:]) + 1
        else:
            return RecursiveVowels(Value[1:]) 
print(RecursiveVowels("house"))