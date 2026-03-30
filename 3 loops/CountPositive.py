#1. Counting Positive Numbers
#Problem: Given a list of numbers, count how many are positive.

numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]

count=0
for chai in numbers:
    if chai>0:
        count=count+1
    
    #count=count+chai#to count sum of number
print(count)
