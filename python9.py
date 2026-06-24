import math

def tri_properties(a, b, c):
    p = a + b + c
    s = p / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    return p, area

s1 = float(input("Enter the first side: "))
s2 = float(input("Enter the second side: "))
s3 = float(input("Enter the third side: "))
res = tri_properties(s1, s2, s3)
print("The perimeter and area are:", res)