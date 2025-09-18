import math

def lcm(x, y):

    return (x * y) // math.gcd(x, y)

def get_positive_integer(prompt):
    while True:

        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a positive integer.")
            else:
                return value
        except ValueError:

            print("Invalid input. Please enter an integer.")

x = get_positive_integer("Enter a value for x: ")
y = get_positive_integer("Enter a value for y: ")

print(f"The LCM of {x} and {y} is = {lcm(x, y)}")