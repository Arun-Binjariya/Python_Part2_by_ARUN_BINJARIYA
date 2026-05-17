fruits=("apple","banana","mango","pineapple","cherry")
print(fruits)
print("1)using for loop")
for i in fruits:
    print(i)
print("2)using while loop")
v=0
while v<len(fruits):
    print(fruits[v])
    v+=1

print("3)using for loop with range")
for x in range(len(fruits)):
    print(fruits[x])