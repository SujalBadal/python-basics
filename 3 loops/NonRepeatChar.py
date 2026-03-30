#Problem: Given a string, find the first non-repeated character.
string="teeteracdcacd"
for char in string:
    print(char)
    if string.count(char)==1:
        print("Char is:",char)
        break#we need first character so break otherwise it entire check