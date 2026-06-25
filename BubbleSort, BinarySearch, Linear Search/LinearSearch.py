
Arr = [1,2,3,4,5]
Item = int(input("Enter the item that you are searching: "))
Found = False
i = 0
while i < 5 and Found == False:
    if Arr[i] == Item:
        print("it is in Array", i)
        Found = True
    i += 1
if Found == False:
    print("Item not found")


# DECLARE Arr : Array [0:4] OF INTEGER
# DECLARE i, x : INTEGER
# DECLARE Item : STRING
# DECLARE Found : BOOLEAN
# x <- 0
# FOR x <- 0 TO 4 :
#   ARR[x] <- x + 1 
# NEXT x
# i <- 0
# Found <- FALSE
# WHILE i < 5 AND Found = False DO
#   IF Arr[i] = Item THEN
#       OUTPUT "IT IS IN ARRAY" , i
#   ENDIF
# ENDWHILE
# IF Found = False THEN
#   OUTPUT "ITEM NOT FOUND"
# ENDIF

