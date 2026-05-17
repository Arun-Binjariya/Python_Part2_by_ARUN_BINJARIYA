x=[1,2,3,4,5]
y=[i for i in x]
print(y)
z=[i for i in x if i%2==0]
print(z)
l1=[1,3,2,70,32,4]
l2=[]
for i in l1:
    l2.append(i)
print(l2)
l3=[45,546,34,6,53,2,6,54,76]
l4=[]
for j in l3:
    if j >= 50:
        l4.append(j)
print(l4)