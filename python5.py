def sign_check(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

a = float(input("Enter a number to check: "))

result = sign_check(a)

print("The number is:", result)