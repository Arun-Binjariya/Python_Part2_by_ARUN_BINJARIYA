x=23
print(x)
def hello():
    global x
    x=45
    return x
print(hello())
print(x)