#Problem: Write a function that takes variable number of arguments and returns their sum.
#args used to take multiple parameter but we dont know how much
#to perform o/p we used loop in argss
def sum_all(*args):
    print(args)
    for i in args:
        print(i * 2)
    return sum(args)

print(sum_all(1, 2, 3))
# print(sum_all(1, 2, 3, 4, 5))
# print(sum_all(1, 2, 3, 4, 5, 6, 7, 8))