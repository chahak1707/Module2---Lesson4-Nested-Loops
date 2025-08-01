Word=input("Please enter your word:")
Char=input("Please enter the character:")
i=0
count=0
while i<len(Word):
    if Word[i]==Char:
        count=count+1
    i=i+1
print("Total number of times",Char,"occured=",count)