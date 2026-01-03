file=open("my stuff.txt","r")
counter=0
content=file.read()
x=content.split("\n")
for i in x:
    if i :
        counter+=1
print("this is the number of lines in the file")
print(counter)