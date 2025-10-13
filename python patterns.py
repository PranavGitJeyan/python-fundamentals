#1Right shifted increasing triangle(Pyramid)
n=5
for i in range(n): #0,1,2,3,4 we get 5 values
    for j in range(i,n):
        print("",end=" ")#for both end=" " space was given but to get output same as#4 you should give space for print(" ")the one befor end=
    for i in range(i+1):
        print("*",end=" ")#but we won't get a right angle triangle
    print()#This print()is for going to next line after each iteration
print()#This print() is for giving space between triangle


#2Right angled increasing triangle on the start
n=5
for i in range(n):
    for j in range(i+1):
        print("*",end=" ")
    print()
print()    


#3Right angled decreasing triangle on the start
n=5
for i in range(n):
    for j in range(i,n):
        print("*",end=" ")
    print()
print()

#4Right angled increasing triangle on the end
#combination of decreasing white pace traingle and increasing star traingle
n=5
for i in range(n):
    for j in range(i,n):
        print(" ",end=" ")#space given for all containg " "
    for j in range(i+1):
        print("*",end=" ")
    print()
print()
#5Right angled decreaisng triangle on the end
#Combunation of blank increasing triangle and decreasing star traingle
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()
print()
#6Right angled decreaisng triangle on the end(stars have no space between them)
#Combunation of blank increasing triangle and decreasing star traingle
n=5
for i in range(n):
    for j in range(i+1):
        print("",end=" ") #space for " " given only to range(i+1) print statement
    for j in range(i,n):
        print("*",end="")
    print()
print()
#7 Hill pattern
n=5
for i in range(n):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i+1): #either one of the i+1 subtract 1 i.e i+1-1=i
        print("*",end=" ")
    for j in range(i):
        print("*",end=" ")
    print()
print()
#8 Reverse Hill pattern
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1): #either one of the n subtract 1 i.e n-1
        print("*",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()
print()
#9 Diamond
n=5
for i in range(n):
    for j in range(i,n):
        print(" ",end=" ")
    for j in range(i):
        print("*",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()
n=5
for i in range(n):
    for j in range(i+1):
        print(" ",end=" ")
    for j in range(i,n-1):
        print("*",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()
print()
#10 Double Hill
n=5
for i in range(n):
    for j in range(i,n):
        print("",end=" ")#we do not give space for imaginary right triangle because in the outpu we see when starting from left to right the imaginary space
    for j in range(i+1): #appear to be right angled decreasing but after the 1st hill the imaginary triangle is not rightangled so have to give space for
        print("*",end=" ")#imaginary decreasing pyramid
    for j in range(i,n-1):
        print(" ",end=" ")
    for j in range(i+1):
        print("*",end=" ")
    print()
print()
#11 reverse pyramid
n=5
for i in range(n):
    for j in range(i+1):
        print("",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()
print()
#12 Butterfly
n=4
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    for j in range(i,n-1):
        print(" ",end=" ")
    for j in range(i+1):
        print("*",end="")  #for i =1 j in range(1+1)=2 ,range=0,1 i.e two stars formed,IF end=" " with space then there will be space between the 
    print()                #two stars
n=4
for i in range(n):
    for j in range(i,n):
        print("*",end="")
    for j in range(i):
        print(" ",end=" ")#here space given for both " " and end=" " therefore for i=2 range=0,1 hence two blank space created and due to end=" "
    for j in range(i,n): #with a space hence two blank spaces between them again space between them due to space given in end,total 3 blank spaces 
        print("*",end="") 
    print()
print()
#12 sandglass
n=5
for i in range(n):
    for j in range(i+1):
        print("",end=" ")
    for j in range(i,n):
        print("*",end=" ")
    print()
n=5
for i in range(n):
    for j in range(i,n):
        print("",end=" ")#since nothing between"" therefore for end=" " we give space space as now it behaves like proper indentation
    for j in range(i+1):
        print("*",end=" ")
    print()
print()
