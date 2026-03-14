'''str=input('enter the str:')
rev=str[::-1]
if str==rev:
    print('Palindrome')
else:
    print('Not Palindrome')'''


lst = ['likil','hello','hai']

for word in lst:
    rev = word[::-1]
    if word == rev:
        print(word, 'is Palindrome')
    else:
        print(word, 'is Not Palindrome')