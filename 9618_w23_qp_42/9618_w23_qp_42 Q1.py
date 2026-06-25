StackVowel = [None]*100
StackConsonant = [None]*100
VowelTop = 0
ConsonantTop = 0  

def PushData(pLetter):
    global StackVowel, StackConsonant, VowelTop, ConsonantTop
    if pLetter in ["a","e","i","o","u"]:
        if VowelTop > 99:
            print("Stack is Full")
        else:
            StackVowel[VowelTop] = pLetter 
            VowelTop += 1
    else:
        if ConsonantTop > 99:
            print("Stack is Full")
        else:
            StackConsonant[ConsonantTop] = pLetter 
            ConsonantTop += 1

def ReadData():
    try:
        file = open("StackData.txt", 'r')
        line = file.readline().strip()
        while line != "":
            PushData(line)
            line = file.readline().strip()
        file.close()
    except IOError as e:
        print("File not found ", e)


def PopVowel():
    global StackVowel, VowelTop
    if VowelTop == 0:
        return "No data"
    VowelTop -= 1
    return StackVowel[VowelTop]


def PopConsonant():
    global StackConsonant, ConsonantTop
    if ConsonantTop == 0:
        return "No data"
    ConsonantTop -= 1
    return StackConsonant[ConsonantTop]


ReadData()
Letters = ""

for i in range(5): 
    Flag = False 
    while Flag == False: 
        Choice = input("Vowel or Consonant: ").lower() 
        if Choice == "vowel": 
            Data = PopVowel() 
            if Data != "No data": 
                Letters = Letters + Data
                Flag = True 
            else: 
                print("No vowels left")
        elif Choice == "consonant": 
            Data = PopConsonant() 
            if Data != "No data": 
                Letters = Letters + Data
                Flag = True 
            else: 
                print("No consonants left") 

print(Letters)