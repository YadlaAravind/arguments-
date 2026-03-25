# 1 keyword and positional arguments
'''def details(id,name,gmail):
    id=20
    name="aravind"
    gmail="a@gmail.com"
    print(id,name,gmail)
details(id="id",name="name",gmail="gmail")'''#step1

'''def details(id,name,gmail):
    print(id,name,gmail)
details(id="id",name="name",gmail="gmail")

details(id=20,name="ajay",gmail="a@g,ail.com")#step2
details(30,"jeswanth","j@gmail.com")#step3
details("jeswanth" ,30,"g@gmail.com")#step4
details(gmail="j@mail.com",name="jeswantha",id=50)'''#step5

#swapping
'''a=10
b=20
a,b=b,a
print(a)
print(b)'''

'''a=10
b=20
temp=a
a=b
b=temp
print(a)
print(b)'''

'''a=10
b=20
a=a+b
b=a-b
a=a-b
print(a)
print(b)'''

'''a=10
b=20
a=a+b
b=a-b
a=a-b
print("after swaping is a=%d,b=%d"%(a,b))'''


# 2 default arguments
'''def grocery(iteams,price):
    print("iteam is %s" %iteams)
    print("price is %d" %price)
grocery("sugar",200)


def grocery(iteams="sugar",price=200):

    print("iteam is %s" %iteams)
    print("price is %d" %price)
grocery()

def grocery(iteams,price=200):
    print("iteam is %s" %iteams)
    print("price is %d" %price)
grocery("dhal")

def grocery(iteams="dhal",price):#non default arg follows def arg
    print("iteam is %s" %iteams)
    print("price is %d" %price)
grocery(500)#error'''


'''def bakkery(cakename,price,qty):
    print("cake name is %s" %cakename)
    print("price is %d" %price)
    print( "qty is%d" %qty)
bakkery("cool cake",500,1)'''


'''
def bakkery(cakename="cool cake",price=200,qty=1):
    print("cakename is %s" % cakename)
    print("price is %d" % price)
    print( "qty is %d" % qty)
bakkery()'''
'''def bakkery(cakename="cool cake", price=200, qty=1):
    print("cake name is %s" % cakename)
    print("price is %d" % price)
    print("qty is %d" % qty)

bakkery()'''


# * arguments

'''
a=[1,2,3,4,56]
print(a)
print(*a)
print(type(a))'''
'''
a=(1,2,3,4,56)
print(a)
print(*a)
print(type(a))

a={1,2,3,4,56}
print(a)
print(*a)
print(type(a))'''
'''
a={"name":"pooja","year":2026}
print(a)
print(*a)'''

'''
a,b,c=1,2,3,4,56
print(a)
print(b)
print(c)#error'''

'''
*a,b,c=1,2,3,4,56
print(*a)
print(b)
print(c)

a="codegnan"
print(a)
print(*a)'''

'''
def maximum(a, b, c):
    print( max(a, b, c))

(maximum(10, 25, 15))'''

#variable lengtha arguments
'''
def check(*a):
    print(a)
    print(type(a))
check()

check(2,3,4,5,6)
d=[2,3,4,5,6]
check(*d)
e={4,6,98,0}
check(*e)
f={"name":"aravind","clas":"btech"}
check(*f)'''

'''
def check(*a):
    d=1# creating a vaiable
    
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
          d+=i
          print(d)

check()
check(2,3,4,5,6)
check(1,2,3,4,4.5,6.7)
check(1,2,3,34,6.7,8.9,"pooja",5+7j,True)'''

#** args(kwargs)


'''def check2(**a):
    print(a)
    print(type(a))
check2()
details={"idnos":[12,30,90],
         "name":["aravind","jas","rev"],"status":["a","j","r"]
         }
check2(**details)'''

'''
def check2(**a):
    print(a)
    print(type(a))

    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a([i]))
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)

check2()
details={"idnos":[12,30,90],
         "name":["aravind","jas","rev"],
         "status":["a","j","r"]
         }
check2(**details)'''


'''def final(*a,**b):
    d=2
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("keys is:",i)
        print("values is",j)
final()
data=(2,3,4,5,6,6.6)
final(*data)
details={"idnos":[12,30,90],
         "name":["aravind","jas","rev"],
         "status":["a","j","r"]
         }
final(**details)'''


#
'''name=input("enter the name")
for i in name:
    print(i,"-",ord(i))'''

#globaland local variable
#first case
'''a=3
def check():
    print("inside value is:",a)
check()
print("outside value is:",a)'''
    

#second case
'''a=4
def check():
    a=5
    a=a**5
    print("inside value is:",a)
check()
print("outside value is:",a) '''

#third case of both local and variable
'''a=2
b=9
def check():
    a=10
    print("inside value is",a)
    a=3
    print("update value is:",a)
    b=13#local variable
    b=b+a
    print("value if b is:",b)
check()
print("a value is",a)
print("b value is",b)'''


#usage of global keyword
'''a=2

def check():
    global a
    print("inside value is",a)
    a=3
    print("update value is:",a)
    global b
    b=13#local variable
    b=b+a
    print("value if b is:",b)
check()
print("a value is",a)
print("b value is",b)'''


#genetors
'''a=[i in i range(160]
print(a)
print(type(a))'''
'''
a=(i for i in range(12))
print(*a)
print(type(a))'''

'''
a=(i for i in range(12))
#print(list(a))
#print(tuple(a))
print(set(a))
print(type(a))'''

'''a,b=[int(x) for x in input("enter the number:").split(",")]
def check(a,b):
    while(a<b):
        yield a
        a=a+1
        yield a
print(*check(a,b))'''


'''
a,b=[int(x) for x in input("enter the number:").split(",")]
def check(a,b):
    while(a<b):
        
        a=a+1
        return a
print(check(a,b))'''








#yield vs return
'''def mygen():
   # return "python"
    #return"c"
    #return"java"
    return"python","java","c"
print(*mygen())'''

'''def mygen():
    yield"apple"
    yield"c"
    yield"java"
print(*mygen())
v=mygen()
print(next(v))
print(next(v))
print(next(v))'''
'''



















print("*")
print("**")
print("***")
print("****")

n=4
for i in range(1, n+1):#rows
    for j in range(i):#columns
      print("*",end=" ")
    print()
'''

'''
n = 4

for i in range(1, n+1):        # rows
    for j in range(i):         # stars
        print("*", end=" ")
    print()
'''

'''


n=4
for i in range(1,n+1):
    for j in range(n-1+1):
        print("*", end=" ")
    print()
'''

'''

n = 4

for i in range(1, n+1):
    for j in range(n-i+1):
        print("*", end=" ")
    print()

'''
'''
n = 4

for i in range(1, n+1):
    print(" "*(n-i) + "* "*i)'''


'''
"n = 5
for i in range(1, n+1):
    print("* " * i)
for i in range(n-1,0,-1):
    
     print(" *"*i)'''
'''
n=5
for i in range(1,n+1):
    print("*"*i)
print()

n=5
for i in range(n-1,0,-1):
    print("*"*i)
print()'''
'''
n=5
for i in range(1,n+1):
    print(" "*(n-i) + "* "*(2*i-1))


for i in range(n-1,0,-1):
    print(" "*(n-i) + "* "*(2*i-1))'''


'''
data = list(map(int, input("enter the num:").split(",")))
print(data[::2])

'''
def filter_nums(*nums):
    for i in nums:
        if i > 20:
            yield i

for i in filter_nums(10, 25, 30, 5, 50):
    print(i)



































