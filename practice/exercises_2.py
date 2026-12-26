a=float(input("length of side a:"))
b=float(input("length of side b:"))
hypotenuse= (a**2 + b**2)**0.5 #pythagoreus theorum
print("length of hypotenuse:",hypotenuse) #length of hypotenuse

anything = int(input("Enter a number: "))
something = anything ** 2.0
print(anything, "to the power of 2 is", something)

fnam = input("May I have your first name, please? ")
lnam = input("May I have your last name, please? ")
print("Thank you.")
print("\nYour name is " + fnam + " " + lnam + ".")

leg_a = float(input("Input first leg length: "))
leg_b = float(input("Input second leg length: "))
print("Hypotenuse length is " + str((leg_a**2 + leg_b**2) ** .5))

hour = int(input("Starting time (hours): "))
mins = int(input("Starting time (minutes): "))
dura = int(input("Event duration (minutes): "))
# find a total of all minutes
# find a number of hours hidden in minutes and update the hour
# correct minutes to fall in the (0..59) range
# correct hours to fall in the (0..23) range
if (mins+dura)>60:
   print(hour+1,":",(mins+dura)-60,sep="")
else:
    print(hour, ":", mins+dura, sep='')

hour = int(input("Starting time (hours): "))
mins = int(input("Starting time (minutes): "))
dura = int(input("Event duration (minutes): "))
mins = mins + dura # find a total of all minutes
hour = hour + mins // 60 # find a number of hours hidden in minutes and update the hour
mins = mins % 60 # correct minutes to fall in the (0..59) range
hour = hour % 24 # correct hours to fall in the (0..23) range
print(hour, ":", mins, sep='')

year=int(input("enter the year:"))
if year>1582:
   if year%4 !=0:
    print("its common year")
   elif year%100 !=0:
    print("its leap year")
   elif year%400 !=0:
    print("its common year")
   else:
    print("its leap year")
else:
    print("Not within the Gregorian calendar period")


