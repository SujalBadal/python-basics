order_size=input("Enter order size (Small/Medium/Large):")
extra_shot=input("Enter Yes or No:")

if extra_shot=="Yes":
    coffee=order_size+ " coffee with an extra shot"
else:
    coffee=order_size+" coffee"
print(coffee)