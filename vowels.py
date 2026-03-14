'''word = input("Enter a word: ")

vowels = "aeiouAEIOU"
count =lst 0

for char in word:
    if char in vowels:
        count += 1

print("Nlstumber of vowels:", count)
for char in word:
    if char in vowels:
        print(char, end=" ")'''


'''lst = ["hello", "Asfa", "cat", "chocolate"]

vowels = "aeiouAEIOU"

for word in lst:
    print(word, "->", end=" ")
    
    for char in word:
        if char in vowels:
          print(char, end=" ")
    
    print()'''
    
'''lst=['hello','hi','you']
count=0

for i in lst:
    for ch in i:
        if ch.lower() in "aeiouAEIOU":
        count+=1'''
        
'''lst = ["hello", "hi", "you"]

vowels = "aeiouAEIOU"

for word in lst:
    print(word, "->", end=" ")
    
    for char in word:
        if char in vowels:
            print(char, end=" ")
    
    print()'''
    
'''lst=['hello','hi','you']
count=0

for i in lst:
    for ch in i:
        if ch.lower() in "aeiouAEIOU":
        count+=1'''
        
'''lst = ["hello", "hi", "you"]

vowels = "aeiouAEIOU"
count=0
for word in lst:
    print(word, "->", end=" ")
    print("Number of vowels:", count)
    for char in word:
     if char in vowels:
        print(char, end=" ")'''
 
 
'''lst=['hello','hi','you']
tcount=0
wcount=0

for i in lst:
    wcount=0
    for ch in i:
        if ch.lower() in "aeiouAEIOU":
            tcount+=1
            wcount+=1
    print("Word Count of {} is:".format(i),wcount)
print("Total Count of Vowels:",tcount)'''


'''lst=['hello','hi','you']
tcount=0
#char = []

for i in lst:
    wcount=0
    char = []
    for ch in i:
        if ch.lower() in "aeiouAEIOU":
            tcount+=1
            wcount+=1
            char.append(ch)
    print("Word Count of {} is:".format(i),wcount,char) 
print("Total Count of Vowels:",tcount)'''

'''lst = []
n = int(input("Enter number of words: "))

for i in range(n):
    word = input("Enter word: ")
    lst.append(word)

tcount = 0

for i in lst:
    wcount = 0
    char = []
    for ch in i:
        if ch.lower() in "aeiouAEIOU":
            tcount += 1
            wcount += 1
            char.append(ch)
    print("Word Count of {} is:".format(i), wcount, char)

print("Total Count of Vowels:", tcount)'''
        


'''no=int(input('Enter How many words you want to enter:'))
lst=[]
i=0
while i<no:
    word=input("Enter the word:")
    lst.append(word)
    i=i+1
print(lst)
ch=input("Do you want to execute the program y/n:")
if ch=='y':
    tcount=0
    
    for i in lst:
        wcount=0
        char=[]
        for ch in i:
            if ch.lower() in "aeiou":
                tcount+=1
                wcount+=1
                char.append(ch)
        print("Word Count of {} :".format(i),wcount,char)
        
    print("Total Count of Vowels:",tcount)
else:
    print('I Quit')'''
    
    

no = int(input('Enter how many words you want to enter: '))
lst = []

i = 0
while i < no:
    word = input("Enter the word: ")
    lst.append(word)
    i = i + 1

print(lst)

choice = input("Do you want to execute the program y/n: ")

if choice.lower() == 'y':

    vowel_words = []
    no_vowel_words = []

    for i in lst:
        has_vowel = False

        for letter in i:
            if letter.lower() in "aeiou":
                has_vowel = True

        if has_vowel:
            vowel_words.append(i)
        else:
            no_vowel_words.append(i)

    print("Words having vowels:", vowel_words)
    print("Words having no vowels:", no_vowel_words)

else:
    print("I Quit")
