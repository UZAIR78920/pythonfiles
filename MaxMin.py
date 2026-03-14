# Program to find maximum and minimum of two numbers using list

# Program to find maximum and minimum of two numbers using list

'''# static values
a = 10
b = 25

# storing numbers in list
numbers = [a, b]

# finding maximum and minimum
maximum = max(numbers)
minimum = min(numbers)

# printing result
print("Numbers in the list:", numbers)
print("Maximum number is:", maximum)
print("Minimum number is:", minimum)'''



'''# taking input from user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# storing numbers in list
numbers = [a, b]

# finding maximum and minimum
maximum = max(numbers)
minimum = min(numbers)

# printing result
print("Numbers in the list:", numbers)
print("Maximum number is:", maximum)
print("Minimum number is:", minimum)'''


'''# Program to find maximum and minimum using list

lst = []

# taking two numbers into list
for i in range(2):
    num = int(input("Enter number: "))
    lst.append(num)

# finding maximum and minimum
maximum = max(lst)
minimum = min(lst)

# printing results
print("List:", lst)
print("Maximum number:", maximum)
print("Minimum number:", minimum)'''


'''# Program to find maximum and minimum using dynamic list

lst = []

n = int(input("How many numbers do you want to enter: "))

for i in range(n):
    num = int(input("Enter number: "))
    lst.append(num)
maximum = max(lst)
minimum = min(lst)

print("List:", lst)
print("Maximum number:", maximum)
print("Minimum number:", minimum)'''


'''# Function to find maximum and minimum
def find_max_min(lst):
    print("List:", lst)
    print("Maximum number:", max(lst))
    print("Minimum number:", min(lst))

# main program
lst = []

n = int(input("How many numbers do you want to enter: "))

for i in range(n):
    num = int(input("Enter number: "))
    lst.append(num)

# calling the function
find_max_min(lst)'''

'''# Function to find maximum and minimum
def find_max_min(lst):
    maximum = max(lst)
    minimum = min(lst)
    return maximum, minimum

# main program
lst = []

n = int(input("How many numbers do you want to enter: "))

for i in range(n):
    num = int(input("Enter number: "))
    lst.append(num)

# calling the function
max_num, min_num = find_max_min(lst)

print("List:", lst)
print("Maximum number:", max_num)
print("Minimum number:", min_num)'''


'''def calc(lst):
    n=len(lst)
    sum=0
    for i in lst:
        sum=sum+i
        avg=sum/n
    print('Sum:',sum)
    print('Avg:',avg)
    
lst=[int(x)for x in input('Enter the Numbers:').split()]
calc(lst)'''


'''a=10
#print(a)
def myfun():
    a=20
    print(a)
    
myfun()
#print(a)'''


'''a=10
print(a)
def myfun():
    global a
    a=20
    print(a)
    
myfun()
print(a)'''



'''a=10
print(a)
def myfun():
    b=20
    c=a+b
    print(c)

myfun()
print(a)'''


'''lst = [1,2,3,4,5]
print(lst)

def myfun():
    global total
    total = 0
    for i in lst:
        total = total + i
    print("Sum inside function:", total)

myfun()
print("Sum outside function:", total)'''


'''n=int(input('Enter No:'))
fact=1
for i in range(1,n+1):
    print('i',i,'fact',fact)
    fact=fact*i
print(fact)'''


'''n=int(input('Enter No:'))
fact=1
print('i','fact')
for i in range(1,n+1):
    print(i,fact)
    fact=fact*i
print("factorial",fact)'''


def fact(n):
    if n==0:
        result=1
    else:
        result=n*fact(n-1)
        print(n,result)
    return result
    
print(fact(5))

