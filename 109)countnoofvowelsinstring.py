# count number of vowels in a string
string=input("enter a string")
count=0
for letter in string:
    if letter in "aeiou" or letter in "AEIOU":
        count=count+1
print(count)