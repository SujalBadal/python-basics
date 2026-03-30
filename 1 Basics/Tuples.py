#()
tea_types=("Black","Green","Oolong")
#tea_types[0]="Lemon"#error
print(len(tea_types))
more_tea=("Herbal","Earl Grey","Herbal")
all_tea=tea_types+more_tea
print(all_tea)
if "Green" in all_tea:
    print("I have Green tea")

print(more_tea.count("Herbal"))
#Nested tuple 
ex=("hi",(1,2,3,4),"hello")