
#make using list[] same string jaise slicing
list=[1,2["apple","mango"],8,9]#nested list
tea_varities=["Black","Green","Oolang","White"]
tea_varities[3]="Herbal"
#print(tea_varities[1:2])#green
#tea_varities[1:2]="Lemon"#it do slicing then insrt at 2 lemon bc it treat as array
#  op ['Black', 'L', 'e', 'm', 'o', 'n', 'Oolang', 'Herbal']
#tea_varities[1:2]=["Lemon"]#['Black', 'Lemon', 'Oolang', 'Herbal']

print(tea_varities)
for tea in tea_varities:
   # print(tea,end="-")
    print(tea)

tea_varities.append("Oolong")   
if "Oolong" in tea_varities:
    print("I have oolong tea")

tea=["Lemon","Ginger","Mint","Masala"]
print(tea.pop())#delete from last and show what delete    
print(tea.remove("Mint"))#it give none
tea.insert(1,"White")

#tea_copy=tea#it refer reference
tea_copy=tea.copy()#copy() method create actual copy
tea_copy.append("salt")
print(tea)
print(tea_copy)

#list comprehensation
squared_num=[x**2 for x in range(10)]
print(squared_num)
cube_num=[y**3 for y in range(5)]
print(cube_num)