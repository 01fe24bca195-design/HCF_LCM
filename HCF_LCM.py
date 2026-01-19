a, b = 12, 18
x, y = a, b
while b:
    a, b = b, a % b
hcf = a
lcm = (x * y) // hcf
print(hcf, lcm)
