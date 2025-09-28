while True:
    n = int(input("Enter an odd number (n ≥ 5): "))
    if n < 5:
        print("Number must be at least 5.")
        continue
    if n % 2 == 0:
        print("Number must be odd.")
        continue
    break

print("\nFixed 9x9 Rhombus:")
fixed_n = 9
for i in range(1, fixed_n + 1, 2):
    print(" " * ((fixed_n - i)//2) + "*" * i)
for i in range(fixed_n - 2, 0, -2):
    print(" " * ((fixed_n - i)//2) + "*" * i)

print(f"\nRhombus for n = {n}:")
for i in range(1, n + 1, 2):
    print(" " * ((n - i)//2) + "*" * i)
for i in range(n - 2, 0, -2):
    print(" " * ((n - i)//2) + "*" * i)
