#Problem: Keep asking the user for input until they enter a number between 1 and 10.



while True:
    number=int(input("enter value btn 1 to 10: "))
    if 1<=number<=10:
        print("Thanks")
    else:
        print("Invalid input")
        exit()