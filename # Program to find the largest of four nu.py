# Program to find the largest of four numbers

# Taking input from the user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))
d = int(input("Enter fourth number: "))

# Checking the largest number
if a >= b and a >= c and a >= d:
    largest = a
elif b >= a and b >= c and b >= d:
    largest = b
elif c >= a and c >= b and c >= d:
    largest = c
else:
    largest = d

# Displaying the result
print("The largest number is:", largest)