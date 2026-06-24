def area_tri(b, h):
    return 0.5 * b * h

base = float(input("Enter the base of the triangle: "))
height = float(input("Enter the height of the triangle: "))
res = area_tri(base, height)
print("The area of the triangle is:", res)