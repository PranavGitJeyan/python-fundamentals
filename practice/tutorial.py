#Last digit of a number
try:
   
    number=int(input("Enter the numbers:"))
    last_digit=abs(number)%10
    print(last_digit)
except ValueError:
    print("Enter a number")
#or
while True:
    user_input = input("Enter a number (or 'q' to quit): ")
    
    if user_input.lower() == 'q':
        break
        
    try:
        print(abs(int(user_input)) % 10)
    except ValueError:
        print("Invalid input! Please enter a valid integer.")
#First digit of a number
n =input("Enter the scores with spaces between them:")
arr = list(map(int, n.split()))
print(n)
print(arr)
if True:
    del arr[1:]
    print(arr)
else:
    print()

    
   


        
    


    
    
