import math
def vol_sphere(radius):
    v = 4/3*math.pi*radius**3
    return v

r = float(input("Enter radius:"))
res = vol_sphere(r)
print("Volume = ",res)
