#Problem: Determine if a fruit is ripe, overripe, or unripe based on its color. (e.g., Banana: Green - Unripe, Yellow - Ripe, Brown - Overripe)


#Nested conditin
fruit = "Banana"
color = "Yellow"

if fruit == "Banana":
    if color == "Green":
        print("Unripe")
    elif color == "Yellow":
        print("Ripe")
    elif color == "Brown":
        print("OverRipe")
colour=input("Enter present colour of Banana:")




#My way
if colour=="Green":
    print("Unripe") 
elif colour=="Yellow":
    print("Ripe")
elif colour==("Brown"):
    print("Overripe")
else:
    print("Generally banan dont have this colour")