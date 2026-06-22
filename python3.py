def compound_interest(p, r, t):
    total_amount = p * ((1 + (r / 100)) ** t)
    interest = total_amount - p
    
    return interest

p = int(input("Enter principal"))
r = int(input("Enter rate"))
t = int(input("Enter time"))

print("The coumpound interest is:", compound_interest(p, r, t))