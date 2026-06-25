def Unknown(X,Y):
    if X < Y:
        print(X+Y)
        return Unknown(X+1,Y)*2
    else:
        if X == Y :
            return 1
        else:
            print(X+Y)
            return Unknown(X-1, Y) // 2

print("X = 10 , Y = 15 ")
print(Unknown(10,15))
print("X = 10 , Y = 10 ")
print(Unknown(10,10))
print("X = 15 , Y = 15 ")
print(Unknown(15,10))       


def IterativeUnknown(X,Y):
    Total = 1
    if X < Y:
        while X < Y :
            print(X+Y)
            Total *= 2
            X += 1
        return Total
    else:
        if X == Y:
            return 1
        else:
            while X > Y :
                print(X+Y)
                Total //= 2
                X -= 1
            return Total

print("X = 10 , Y = 15 ")
print(IterativeUnknown(10,15))
print("X = 10 , Y = 10 ")
print(IterativeUnknown(10,10))
print("X = 15 , Y = 15 ")
print(IterativeUnknown(15,10))    