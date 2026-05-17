# longest word in a string
string=input("enter string:")
words=string.split()
print(max(words, key=len))