
def celsius_to_fahrenheit(c):
    f = (c * 9/5) + 32
    return f

def fahrenheit_to_celsius(f):
    c = (f - 32) * 5/9
    return c

print("Temperature Converter")
print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter your choice: "))

if choice == 1:
    c = float(input("Enter Celsius: "))
    print("Fahrenheit:", celsius_to_fahrenheit(c))

elif choice == 2:
    f = float(input("Enter Fahrenheit: "))
    print("Celsius:", fahrenheit_to_celsius(f))

else:
    print("Invalid choice")
							
