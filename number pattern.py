#Number patterns(SAME LOGIC AS "*" PATTERNS)NOTE('p'written before the column loop only when the output has same number occuring in every column in a pattern
#A: THE pattern increases rowise therefore p=1 will be given beofre the for loop of row
#1
n=5
p=1
for i in range(n):#p=1 written before this for loop therefore p+=1 written in indentation of this for loop
    for j in range(i,n):
        print(p,end=" ")
    p+=1
    print()
print()
#2
n=5
p=5
for i in range(n):
    for j in range(i+1):
        print(p,end=" ")
    p-=1
    print()
#or
n=5
for i in range(n):
    for j in range(i+1):
        print(i+1,end=" ")
    print()
print()
#3 alternate number pattern
#a)right angle triangle type
n=5
for i in range(n):
    for j in range(i+1):
        if (i%2==0):
            print("1",end=" ")
        else:
            print("2",end=" ")
    print()
print()
#b)hill type
n=5
for i in range(n):
    for j in range(i,n):
        print("",end=" ")
    for k in range(i+1):
        if (i%2==0):
            print("#",end=" ")
        else:
            print("$",end=" ")
    print()
print()
#4 Diamond type
#a)increasing by 1
n=5
p=1
for i in range(n-1):  #note diamond is not a pyrimad upward and downward type
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print(p,end=" ")
    for j in range(i+1):
        print(p,end=" ")
    p+=1
    print()
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print(p,end=" ")
    for j in range(i,n):
        print(p,end=" ")
    p+=1
    print()
print()
#b)
n=5
p=1
for i in range(n-1):  
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print(p,end=" ")
    for j in range(i+1):
        print(p,end=" ")
    p+=1
    print()
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print(p,end=" ")
    for j in range(i,n):
        print(p,end=" ")
    p-=1
    print()
print()
#B:THE pattern increases by 1 columnwise therefore p=1 will be written before for loop of column
#1
n=5
for i in range(n):
    p=1
    for j in range(i+1):#p=1 written before this for loop therefore for  p+=1 indentation is written for this for loop 
        print(p,end=" ")
        p+=1    
    print()
print()
#2 Hill pattern
n=5
for i in range(n):
    p=1
    for j in range(i,n):
        print("",end=" ")
    for j in range(i+1):
        print(p,end=" ")
        p+=1
    print()
print()
#3 triangle with diff start value
#a)starting with highest number aligned
n=5
for i in range(n):
    p=5
    for j in range(i,n):
        print(p,end=" ")
        p-=1
    print()
print()
#b)
n=5
for i in range(n):
    p=5
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n):
        print(p,end=" ")
        p-=1
    print()
print()
#c)1 is aligned
n=5
k=5
for i in range(n):
    p=k
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n):
        print(p,end=" ")
        p-=1
    k-=1#this is in with accordance to row therefore every new row will start with initail number -1
    print()
print()
#4 Hill triangle
n=5
for i in range(n):
    p=1
    for j in range(i,n):#It is a combination of two right angled triangles
        print(" ",end=" ")
    for j in range(i):
        print(p,end=" ")
        p+=1
    for j in range(i+1):
        print(p,end=" ")
        p-=1
    print()
print()
#5 Floyd triange
n=5
p=1#since we don't want same number in column wise and we want to make change row wise therefore written before for loop of row
for i in range(n):
    for j in range(i+1):
        print(p,end=" ")
        p+=1#since written p+= for column part for loop but p=1 for row therefore for i=1,j in range(2)i.e 0,1 ,therefore p=2 for 0 and then again
    print() #p+=1 that is 3 for 1 
print()     #If the p+=1 is for row part then the complete row would have been 2 and then next row would have been 3
n=5
p=1
for i in range(n):
    for j in range(i+1):
        print(p,end=" ")
    p+=1
    print() 
print()     
        

