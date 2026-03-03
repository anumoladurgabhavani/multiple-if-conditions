#multipe-if conditions by using comparision operators
a=5
b=10
if a<b:
    print("true")
if b>a:
    print("greater")
if a!=b:
    print("not equal")
    
a=5
b=10
if a<b:
    print("true")
elif b>a:
    print("greater")
elif a!=b:
    print("not equal")

    
a=5
b=10
if a==b:
    print("true")
if b>a:
    print("greater")
if a!=b:
    print("not equal") 


    
a=5
b=10
if a<b:
    print("true")
if b>a:
    print("greater")
if a==b:
    print("not equal")
elif a!=b:
    print("true")
#logical operators
#and,or not
a=3
b=6
if a<b and b>a:
    print("true")
if a!=b or a==b:
    print("false")
if not a<=b:
    print("less")

#identify operator
a=6
if type(a) is int:
    print("it is int")
if type(a) is not float:
    print("true")

#membership operators
a=[3,4,5,6,7,8,9]
if 3 in a:
    print("true")
if 10 not in a:
    print("false")

