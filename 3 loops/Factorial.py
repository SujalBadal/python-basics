
num=int(input("Enter no to find factorial:"))
fact=1
#usinf for
# for i in range(1,num+1):
#     fact=fact*i
# print(fact)

#using while
while num>0:
    fact=fact*num
    num=num-1
print("Factorial:",fact)