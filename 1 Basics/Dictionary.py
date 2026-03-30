#[1,2,3] 0->1 0is the key and 1 is the value but in we not pass key but in dic we give and value both

chai_types={"Masala":"Spicy","Ginger":"Zesty","Green":"Mild"}

print(chai_types["Masala"])
print(chai_types.get("Masala"))

chai_types["Green"]="Fresh"#update value
chai_types["Early Grey"]="Citrus"#add key
for chai in chai_types:
    #print(chai)#it gives key
    print(chai,chai_types[chai])

for key,value in chai_types.items():
    print(key,value)
if "Masala" in chai_types:
    print("I have masala in chai")

print(len(chai_types))#length
chai_types.pop("Ginger")#provide key
chai_types.popitem()#delete last one
del chai_types["Green"]#delete reference from memeory
print(chai_types)

chai_types_copy=chai_types.copy()#it create entire copy not make reference

#Nested dictionary
tea_shop={
    "chai":{"Masala":"Spicy","Ginger":"Zesty"},
    "tea":{"Green":"Mild","Black":"Strong"}
}

print(tea_shop["chai"])
print(tea_shop["chai"]["Ginger"])

squared_num={x:x**2 for x in range (5)}#x->key & x**2->value
print(squared_num)
#squared_num.clear()#it remove all value return {}

#way to create dic with list
keys=["sun","moon"]
defaul_value="satellite"
new_dict=dict.fromkeys(keys,defaul_value)
print(new_dict)