def get_circumference(r):
    return 2 * 3.14159 * r

def get_area(r):
    return 3.14159 * (r ** 2)

user_radius = float(input("Enter the radius: "))
calc_circumference = get_circumference(user_radius)
calc_area = get_area(user_radius)
print("Circumference:", calc_circumference)
print("Area:", calc_area)