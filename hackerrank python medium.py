#Task1
#An extra day is added to the calendar almost every four years as February 29, and the day is called a leap day. It corrects the calendar for the fact that our planet takes approximately 365.25 days to orbit the sun. A leap year contains a leap day.
#In the Gregorian calendar, three conditions are used to identify leap years:
#The year can be evenly divided by 4, is a leap year, unless:
#The year can be evenly divided by 100, it is NOT a leap year, unless:
#The year is also evenly divisible by 400. Then it is a leap year.
#This means that in the Gregorian calendar, the years 2000 and 2400 are leap years, while 1800, 1900, 2100, 2200, 2300 and 2500 are NOT leap years. Source
#Task
#Given a year, determine whether it is a leap year. If it is a leap year, return the Boolean True, otherwise return False.
#Note that the code stub provided reads from STDIN and passes arguments to the is_leap function. It is only necessary to complete the is_leap function.
year = int(input())
def is_leap(year):    
    if year%4==0 and year%100!=0:
        return True
    elif year%400==0:
        return True
    else:
        return False
    year=int(input())
print(is_leap(year))

#Task2
#To print a list of all possible coordinates 0<=i<=x,0<=j<=y,0<=k<=z

x = int(input())
y = int(input())
z = int(input())
n = int(input())

coordinates = [(i, j, k) for i in range(x + 1) for j in range(y + 1) for k in range(z + 1) if i + j + k != n]

print(coordinates)

#OR

x = int(input())
y = int(input())
z = int(input())
n = int(input())
list=[]
for i in range(0,x+1):
    for j in range(0,y+1):
        for k in range(0,z+1):
            if (i+j+k)!=n:
                list.append([i,j,k])
print(list)
