#count no of occurrence of each word
string=input("enter string")
count={}
s=string.split()
for i in s:
    count[i] = count.get(i, 0) + 1
print(count)