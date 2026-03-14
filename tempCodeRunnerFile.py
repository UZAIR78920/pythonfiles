lst=['hello','hi','you']
tcount=0
wcount=0

for i in lst:
    wcount=0
    for ch in i:
        if ch.lower() in "aeiouAEIOU":
            tcount+=1
            wcount+=1
    print("Word Count of {} is:".format(i),wcount)
print("Total Count of Vowels:",tcount)