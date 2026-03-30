chai="Masala Chai"
first_char=chai[0]#python count start with 0
print(chai[0:6])#slicing last charcter excluded
#negative indexing also allow

num_list="0123456789"
num_list[:]#print whole string
num_list[3:]#it go to last
print(num_list[:3])#it start with first
num_list[0:7:3]

print("Masala"in chai)#ask question it return T/F
print(chai.lower())
print(chai.upper())
chai.strip()#remove space from front and back
print(chai.replace("Masala","Ginger"))
print(chai)#it still give Masala Chai
print(chai.find("C"))#if not found give -1
chai.count("a")
print(len(chai))


#use of loop to print string
for letter in chai:
    print(letter)


#convert string into list
tea="Lemon,Ginger,Mint,Masala"
print(tea.split(", "))

#convert list into string
tea_variety=['Lemon,Ginger,Mint,Masala']
print(" ".join(tea_variety))


tom="he said, \"tom is a dog\""#by this type use duoble quotes
