'''lst_a = int(input("Enter the max value: "))
lst_b = int(input("Enter the min value: "))

x = lst_a
y = lst_b

while x >= y:
    print('x =', x)
    x = x - 1
    
    if x == y:
        break

print('Out of loop')'''

'''n = int(input("Enter how many numbers: "))

numbers = []   # empty list

i = 0
while i < n:
    value = int(input("Enter the number: "))
    numbers.append(value)
    i = i + 1

print("The list is:", numbers)'''

'''n = int(input("Enter how many numbers: "))

numbers = []

i = 1
while i <= n:
    value = int(input("Enter the " + str(i) + " number: "))
    numbers.append(value)
    i = i + 1

print("The list is:", numbers)
print("The largest number from the list is:", max(numbers))
print("The smallest number from the list is:", min(numbers))'''


no=int(input('how many Nos. you want to enter:'))
i=1
lst=[]
while i<=no:
    a=int(input('Enter the{} number:'.format(i)))
    lst.append(a)
    i=i+1
print('\n You have Entered..:',lst)
print('----Largest & smallest Number----\n')
print('Largest Number is:',max(lst))
print('Smallest Number is:',min(lst))
print()
print('----Search the number----\n')
find=int(input('Enter the Number you want to search:'))
for i in lst:
    if i==find:
        print('Found the Number',i,'at position',lst.index(i)+1)