a=300
b=200
if(a>b):
    print("a is greater than b")
else:
    print("b is greater than a")

a=300
b=200
if(a>b):
    print("a is greater than b")
else:
    print("b is greater than a")

if(a>b):
    print("a is greater than b")
elif(a<b):
    print("b is greater than a")
elif(a==b):
    print("both are equal")

if((30>20) and (20>30)):
    print("Hello")
    for x in range(5):
        if(x==5):
            print(x)


for r in range(4):
    for c in range(4):
        if((r==0)or(r==3)or(c==0)or(c==3)):
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()


