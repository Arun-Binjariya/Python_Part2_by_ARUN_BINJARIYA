student={"name":"arun","age":22,"city":"jodhpur","class":"3rd_year","rollno.":"23EBUCS012"}
print(student)
#all keys
for x in student:
    print(x)
#all values
for x in student:
    print(student[x])
#value method2
for x in student.values():
    print(x)
#both key value
for x,y in student.items():
    print(x,":",y)