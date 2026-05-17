# most frequent character
string=input("enter a string")
char_count={}
for char in string:
    char_count[char]=char_count.get(char,0)+1
print(max(char_count, key=char_count.get))