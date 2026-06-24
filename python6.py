def vol_cylin(r,h):
    v = 22/7 *r**2*h
    return v
a = float(input("Enter radius:"))
b = float(input("Enter height:"))
result = vol_cylin*a,b
print("Vloume =",result)
