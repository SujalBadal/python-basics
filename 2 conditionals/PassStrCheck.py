#Problem: Check if a password is "Weak", "Medium", or "Strong". Criteria: < 6 chars (Weak), 6-10 chars (Medium), >10 chars (Strong).

password=input("Enter your password: ")
char=len(password)

if char<6:
    print("Weak")
elif char<10:
    print("Medium")
else:
    ("Strong")