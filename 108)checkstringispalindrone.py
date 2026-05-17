# check string is palindrome
string=input("enter string")
print(string)
if string == string[::-1]:
    print("string is palindrome")
else:
    print("string is not palindrome")