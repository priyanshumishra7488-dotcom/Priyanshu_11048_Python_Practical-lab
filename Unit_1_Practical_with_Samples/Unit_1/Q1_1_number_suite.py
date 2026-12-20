# Name: Priyanshu Mishra | ERP: 11048 | Unit: 1 | Question: 1.1
while True:
    print("\n1.Prime factors/check  2.Armstrong/Palindrome  3.GCD/LCM  4.Pyramid  5.Exit")
    try:
        ch = int(input("Enter choice: "))
    except ValueError:
        print("Enter a valid number.")
        continue

    if ch == 1:
        n = int(input("Enter a positive number: "))
        if n <= 0:
            print("Number must be positive.")
            continue
        x, factors, d = n, [], 2
        while d <= x:
            while x % d == 0:
                factors.append(d)
                x //= d
            d += 1
        print("Prime factors:", factors)
        print("Prime number" if len(factors) == 1 and factors[0] == n else "Not prime")

    elif ch == 2:
        n = int(input("Enter a number: "))
        s = str(n)
        print("Palindrome" if s == s[::-1] else "Not palindrome")
        total = sum(int(i) ** len(s) for i in s) if n >= 0 else -1
        print("Armstrong" if total == n else "Not Armstrong")

    elif ch == 3:
        a, b = int(input("Enter first number: ")), int(input("Enter second number: "))
        x, y = abs(a), abs(b)
        while y:
            x, y = y, x % y
        gcd = x
        lcm = abs(a * b) // gcd if gcd else 0
        print("GCD:", gcd, "LCM:", lcm)

    elif ch == 4:
        rows = int(input("Enter rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif ch == 5:
        break
    else:
        pass
        print("Invalid choice. Try again.")
