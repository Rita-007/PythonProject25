def f(x):
    y = x**2/2
    return y

a = 0
b = 3
n = 6
X = (b-a)/n

A = 0
x = a
while x < n:
    A += X*f(x)
    x += X

REALA = (b**3/6)-(a**3/6)
print(f"A:{A}", f"REALA = {REALA}")
print(f"difference value:{A-REALA}")