

#prime no->a whole no >1 and not divisible by any no except 1 and itself
number=int(input("Enter no to check: "))
is_prime=True
if number>1:
    for i in range(2,number):
        if number%i==0:
            is_prime=False
            break
print(is_prime)