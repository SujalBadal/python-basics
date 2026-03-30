#Problem: Movie tickets are priced based on age: $12 for adults (18 and over), $8 for children. Everyone gets a $2 discount on Wednesday.
age=int(input("Enter age:"))
day=input("Enter day:")

if age<=18 and day=="Wednesday":
    price=8-2
     
elif age<=18 :
    price=8
    
elif age>18 and day=="Wednesday":
    price=12-2
    
else:
    price=12
   
print(price)        


age = int(input("Enter age: "))
day = input("Enter day: ")

# if age < 18:
#     price = 8
# else:
#     price = 12

# if day == "Wednesday":
#     price -= 2

# print(price)


price = 8 if age < 18 else 12
if day == "Wednesday":
    price -= 2
print(price)