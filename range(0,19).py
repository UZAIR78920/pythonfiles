range(0,19)
start=int(input('Start no:'))
end=int(input('End no:'))
print(range(start,end))

x=int(input('Enter a number:'))
if start <= x <= end:
 if x%2==0:
    print('even')
 else:
    print('odd')