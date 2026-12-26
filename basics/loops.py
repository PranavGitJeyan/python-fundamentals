# Store the current largest number here.
largest_number = -999999999
 
# Input the first value.
number = int(input("Enter a number or type -1 to stop: "))
 
# If the number is not equal to -1, continue.
while number != -1:
    # Is number larger than largest_number?
    if number > largest_number:
        # Yes, update largest_number.
        largest_number = number
    # Input the next number.
    number = int(input("Enter a number or type -1 to stop: "))
 
# Print the largest number.
print("The largest number is:", largest_number)

def greet(name):
    print(f"Hello, {name}!")

result = greet("Alice")  # Output: Hello, Alice!
print(result)            # Output: None (no return statement)

def add(a, b):
    print(a + b)

result = add(3, 5)  # No output, but returns 8
print(result)       # Output: 8

def add(a, b):
    return a + b

result = add(3, 5)  # No output, but returns 8
print(result)       # Output: 8

def greet(name):
    return(f"Hello, {name}!")

result = greet("Alice")  # Output: Hello, Alice!
print(result)            # Output: None (no return statement)

