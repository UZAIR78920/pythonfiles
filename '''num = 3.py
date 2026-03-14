'''num = 3

for i in range(1, 11):
    result = num * i
    print(num, "*", i, "=", result)'''
    
'''num = 7
for i in range(1, 11):
    result = num * i
    print(num, "*", i, "=", result)'''
    



'''num = 3
x = int(input("Enter the range: "))

for i in range(1, x):
    print(num, "*", i, "=", num * i)'''
    
    
'''x = int(input("Enter the last table number: "))

for num in range(2, x+1):
    print("Table of", num)
    
    for i in range(1, 26):
        print(num, "x", i, "=", num*i)
    
    print()'''
    
    
    
'''start = int(input("Enter the starting table: "))
end = int(input("Enter the ending table: "))
r = int(input("Enter the range: "))

for num in range(start, end+1):
    print("Table of", num)
    
    for i in range(1, r+1):
        print(num, "x", i, "=", num*i)
        
    print()'''
    
    
'''tables = [2, 5, 10, 25]

r = int(input("Enter the range: "))

for num in tables:
    print("Table of", num)
    
    for i in range(1, r+1):
        print(num, "x", i, "=", num*i)
    
    print()'''
    
    
    
'''n = int(input("Enter how many numbers in the list: "))

tables = []

for i in range(n):
    num = int(input("Enter the number: "))
    tables.append(num)

r = int(input("Enter the range: "))

for num in tables:
    print("Table of", num)
    
    for i in range(1, r+1):
        print(num, "x", i, "=", num*i)
        
    print()'''
    
    
    
no=int(input('Enter how many nos you want to enter:'))
lst=[]
i=0
while i<no:
    val=int(input('Enter the value:'))
    lst.append(val)
    i+i+1
print(lst)