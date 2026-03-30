#Problem: Recommend a type of pet food based on the pet's species and age. (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).

animal=input("Enter type of animal:").lower()
age=int(input("Enter her age:"))
if animal=="Cat":
    if age>5:
      print("Senior Cat food")
    else:
       print("Regular cat food")
elif animal=="Dog":
    if age <2:
      print("Puppy food")
    else:
       print("Adukt dog foos")  
else:
    print("Not able to suggest")   