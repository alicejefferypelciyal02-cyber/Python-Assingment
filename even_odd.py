
print("Even/Odd and Prime Number Checker")

n = int(input("Enter a number: "))

if n % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")

if n > 1:
    for i in range(2, n):
        if n % i == 0:
            print("The number is Not Prime")
            break
    else:
        print("The number is Prime")
else:
    print("The number is Not Prime")
