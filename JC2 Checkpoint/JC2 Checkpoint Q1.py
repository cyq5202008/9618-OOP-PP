#a
BeverageQueue = [""]*10 # Declare 1D Array to store 10 beverage Name
BeverageRearPointer = 0
BeverageFrontPointer = 0

#bi
def DisplayMenu():
    global BeverageRearPointer, BeverageQueue, BeverageFrontPointer
    try:
        file = open("BeverageData.txt", 'r')
        line = file.readline().strip()
        while line != "":
            print(line)
            line = file.readline().strip()
        file.close()
    except IOError as e:
        print("File Not Found", e)

#bii
def TakeOrder():
    ArrayValidated = []
    MenuList = []
    file = open("BeverageData.txt", 'r')
    line = file.readline().strip()
    while line != "":
        MenuList.append(line)
        line = file.readline().strip()
    file.close()


    line = input("Enter the Beverages that you want to order (Seperate by comma) from the menu displayed: ")
    ListofOrder= line.split(",")
    for i in range(len(ListofOrder)):
        item = ListofOrder[i].strip() 
        if item in MenuList:
            ArrayValidated.append(item)
    
    try:
        file = open("Order.txt", 'w')
        for i in range(len(ArrayValidated)):
            file.write(ArrayValidated[i]+ "\n")
        file.close()
    except IOError as e:
        print("File Not Found", e)


#biii
def EnqueueBeverage(DataToEnqueue):
    global BeverageRearPointer, BeverageQueue, BeverageFrontPointer
    if BeverageRearPointer == 10:
        return False
    else:
        BeverageQueue[BeverageRearPointer] = DataToEnqueue
        BeverageRearPointer += 1
        return True


#biv
def ReadOrderData():
    global BeverageRearPointer, BeverageQueue, BeverageFrontPointer
    try:
        file = open("Order.txt", 'r')
        line = file.readline().strip()
        while line != "":
            print(line)
            EnqueueBeverage(line)
            line = file.readline().strip()
    except IOError as e:
        print("File Not Found", e)
    

#ci
def DequeueBeverage():
    global BeverageRearPointer, BeverageQueue, BeverageFrontPointer
    if BeverageFrontPointer == BeverageRearPointer:
        return ""
    else:
        ReturnData = BeverageQueue[BeverageFrontPointer]
        BeverageFrontPointer += 1
        return ReturnData

#cii
def ServeItem():
    global BeverageRearPointer, BeverageQueue, BeverageFrontPointer 
    Beverage = DequeueBeverage()
    while Beverage != "":
        print("You Ordered", Beverage)
        Beverage = DequeueBeverage()
    print("No more orders to serve")

#d
DisplayMenu()
TakeOrder()
ReadOrderData()
ServeItem()

# Enter the Beverages that you want to order (Seperate by comma) from the menu displayed: Tea, Coffee, Apple Juice, Cold Tea, Smoothie
# Tea
# Coffee
# Smoothie
# You Ordered Tea
# You Ordered Coffee
# You Ordered Smoothie
# No more orders to serve