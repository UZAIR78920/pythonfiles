'''#define function
def add(a,b):
    c=a+b
    return c

x=add(10,20)
x = add(10,20)
x=x+10
print(x)'''


'''def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

def mod(a,b):
    return a%b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition =", add(a,b))
print("Subtraction =", sub(a,b))
print("Multiplication =", mul(a,b))
print("Division =", div(a,b))
print("Modulus =", mod(a,b))'''




'''def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

def mod(a,b):
    return a%b

a=200
b=30

print("Addition =", add(a,b))
print("Subtraction =", sub(a,b))
print("Multiplication =", mul(a,b))
print("Division =", div(a,b))
print("Modulus =", mod(a,b))'''


'''def calc(x,y):
    sum=x+y
    avg=sum/2
    print(sum,avg)
    
a,b=[int(x)for x in input('Enter 2 numbers:').split()]
calc(a,b)'''



'''def check_even_odd(num):
    if num%2==0:
        print("Even Number")
    else:
        print("Odd Number")
        
n=int(input('Enter a number:'))
 
check_even_odd(n)'''



'''lst=[1,2,3,4]
for i in lst:
    if i%2==0:
        print('Even')
    else:
        print('Odd')'''
        
        
def check_even_odd(lst):
    for i in lst:
        if i % 2 == 0:
            print(i, "Even")
        else:
            print(i, "Odd")

lst = [1,2,3,4]
check_even_odd(lst)