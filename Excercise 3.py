import math

#Formula of pythagoras : c = sqrt of (a^2 + b^2)

a = float(input("Enter the value of a: "))
b = float(input("Enter the value of b: "))

c = math.sqrt(pow(a, 2) + pow(b, 2))

print(f"The value of hypotenuse is {round(c,  2)}cm")