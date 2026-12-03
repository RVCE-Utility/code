import math

def f(x):
    return x**2 * math.sin(x)

lower = -50
upper = 50
x = float(input("Enter initial value of x: "))
while x < lower or x > upper:
    print("Initial value must be between -50 and 50.")
    x = float(input("Enter initial value of x: "))
step = float(input("Enter step size: "))
while step <= 0:
    print("Step size must be greater than 0.")
    step = float(input("Enter step size: "))

while True:
    neighbors = []
    if x - step >= lower:
        neighbors.append(x - step)
    if x + step <= upper:
        neighbors.append(x + step)
    best = max(neighbors, key=f)
    if f(best) <= f(x):
        break
    x = best

print("\nMaximum found:")
print("x =", round(x, 4))
print("f(x) =", round(f(x), 4))
