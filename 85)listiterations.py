fruits = ['apple', 'banana', 'orange', 'cherry', 'mango', 'pineapple']
print(fruits)
print("1)using for loop")
for i in fruits:
    print(i)
print("2)using while loop")
v=0
while v<len(fruits):
    print(fruits[v])
    v+=1
print("3)using short hand for loop")
[print(i) for i in fruits]
print("4)using for loop with range")
for x in range(len(fruits)):
    print(fruits[x])