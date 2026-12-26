#Charater pattern
#1 increasing triangle with increasing triangle
n=5
p=65
for i in range(n):
    for j in range(i+1):
        print(chr(p),end=" ")
    p+=1
    print()
print()
#2 decreasing triangle wih decreasing character
n=6
p=90
for i in range(n):
    for j in range(i,n):
        print(chr(p),end=" ")
    p-=1
    print()
print()
#3
#A)Hill pattern and alternate letters(columnwise)
n=6
for i in range(n):
    for j in range(i,n):
        print("",end=" ")#here only end given space as here the pyramid formed where charater increase by 1 for every successive row
    for j in range(i+1):
        if j%2==0:
            print("A",end=" ")
        else:
            print("B",end=" ")
    print()
print()
#or bigger pyramid
n=6
for i in range(n):
    for j in range(i,n):
        print(" ",end=" ")#here space given for both because we are trying to write code for a pyramid whose character increase by 2 in succesive row
    for j in range(i):
        if j%2==0:
            print("A",end=" ")
        else:
            print("B",end=" ")
    for j in range(i+1):
        if j%2==0:#since we want columnwise change
            print("A",end=" ")
        else:
            print("B",end=" ") 
    print()
print()
#B same buut in rowwise
n=6
for i in range(n):
    for j in range(i,n):
        print("",end=" ")#here only end given space as here the pyramid formed where charater increase by 1 for every successive row
    for j in range(i+1):
        if i%2==0:#since we want rowwise change
            print("A",end=" ")
        else:
            print("B",end=" ")
    print()
print()
#4
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")#gives two spaces in a row one for printing" " and the other for ending with space ,total 2 spaces
    for j in range(i,n):
        if i%2==0:
            print("Z",end=" ")
        else:
            print("0",end=" ")
    print()
print()
#5 Diamond
#A
n=5
p=65
for i in range(n-1):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print(chr(p),end=" ")
    for j in range(i+1):
        print(chr(p),end=" ")
    p+=1
    print()
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print(chr(p),end=" ")
    for j in range(i,n):
        print(chr(p),end=" ")
    p+=1
    print()
print()
#B
n=5
p=65
for i in range(n-1):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print(chr(p),end=" ")
    for j in range(i+1):
        print(chr(p),end=" ")
    p+=1
    print()
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print(chr(p),end=" ")
    for j in range(i,n):
        print(chr(p),end=" ")
    p-=1
    print()
print()
#C
n=5
p=65
for i in range(n-1):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print(chr(p),end=" ")
    for j in range(i+1):
        print(chr(p),end=" ")
    p+=1
    print()
n=5
p=65
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print(chr(p),end=" ")
    for j in range(i,n):
        print(chr(p),end=" ")
    p+=1
    print()
print()
#D
n=5
p=65
for i in range(n-1):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print(chr(p),end=" ")
    for j in range(i+1):
        print(chr(p),end=" ")
    p+=1
    print()
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print(chr(p),end=" ")
    for j in range(i,n):
        print(chr(p),end=" ")
    p+=2
    print()
print()
#6 COLUMNWISE
#A increasing
n=5
for i in range(n):
    p=65
    for j in range(i+1):
        print(chr(p),end=" ")
        p+=1
    print()
print()
#B
n=5
for i in range(n):
    p=65
    for j in range(i+1):
        print(chr(p),end=" ")
    p+=1
    print()
print()
#c
n=5
k=65
for i in range(n):
    p=k
    for j in range(i+1):
        print(chr(p),end=" ")
        p+=1
    k+=1    
    print()
print()
#D
n=5
k=90
for i in range(n):
    p=k
    for j in range(i+1):
        print(chr(p),end=" ")
        p+=1
    k-=1    
    print()
print()
#E
n=5
k=78
for i in range(n):
    p=k
    for j in range(i+1):
        print(chr(p),end=" ")
        p-=1
    k+=1    
    print()
print()
#F FLOYD TRIANGLE
n=5
p=65#Since p+=1 for column part for loop for row i=1 range(i+1) is 2 i.e 0,1.That is two times run in column part as for row 2(i=1) the column 
for i in range(n):#is increased by successive letter for each colum of that row i.e B in column1 and C in column 2 but in same row
    for j in range(i+1):
        print(chr(p),end=" ")
        p+=1   
    print()
print()
#G Hill triangle
n=5
for i in range(n):
    p=65
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print(chr(p),end=" ")
        p+=1
    for j in range(i+1):
        print(chr(p),end=" ")
        p+=1
    print()
print()
#Mistake to avoid for #G
n=5
for i in range(n):
    p=65
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print(chr(p),end=" ")
        p+=1
    for j in range(i+1):
        print(chr(p),end=" ")
    p+=1
    print()
print()
#7 printing letter by letter from a word
#A row wise
s="CODER"
n=len(s)
p=0
for i in range(n):
    for j in range(i+1):
        print(s[p],end=" ")
    p+=1
    print()
print()
#Bany word
s=input("Enter word :")
n=len(s)
p=0
for i in range(n):
    for j in range(i+1):
        print(s[p],end=" ")
    p+=1
    print()
print()
#B columnwise
s="CODER"
n=len(s)
for i in range(n):
    p=0
    for j in range(i+1):
        print(s[p],end=" ")
        p+=1
    print()
print()
#C Last letter is aligned #Learn this properly the mechanism
s="CODER"
n=len(s)
k=n-1
for i in range(n):
    p=k
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n):
        print(s[p],end=" ")
        p-=1
    print()
    k-=1
print()
    


    




    

