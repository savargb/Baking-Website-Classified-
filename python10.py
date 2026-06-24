def check_num(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    else:
        return "Zero"

num = float(input("Enter a number to check: "))
res = check_num(num)
print("The number is:", res)