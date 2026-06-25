def Unknown(X,Y):
    if X < Y :
        print(X+Y)
        return Unknown(X+1, Y) *2
    else:
        if X == Y:
            return 1
        else:
            print(X+Y)
            return Unknown(X-1, Y) //2
        
# print("X:10 , Y:15") 
# print(Unknown(10, 15))
# print("X:10 , Y:10")
# print(Unknown(10, 10))
# print("X:15 , Y:10")
# print(Unknown(15, 10))
print("X:20 , Y:15")
print(Unknown(20, 15))


def IterativeUnknown(X,Y):
    if X < Y:
        total =1
        while X != Y:
            print(X+Y)
            X += 1
            total *= 2  
        return(total)
    else:
        if X == Y:
            return 1
        
        else:
            total = 1 
            while X != Y:
                print(X+Y)
                X -= 1
                total = total//2
            return total

# print("X:10 , Y:15") 
# print(IterativeUnknown(10, 15))
# print("X:10 , Y:10")
# print(IterativeUnknown(10, 10))
# print("X:15 , Y:10")
# print(IterativeUnknown(15, 10))
print("X:20 , Y:15")
print(IterativeUnknown(20, 15))