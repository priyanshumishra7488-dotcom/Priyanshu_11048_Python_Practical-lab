# Name: Priyanshu Mishra | ERP: 11048 | Unit: 2 | Question: 2.2
operations = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

def list_sum(items):
    if not items:
        return 0
    return items[0] + list_sum(items[1:])

def search(items, target):
    if not items:
        return False
    mid = len(items) // 2
    if items[mid] == target:
        return True
    if target < items[mid]:
        return search(items[:mid], target)
    return search(items[mid + 1:], target)

def add(a, b=0):
    global operations
    operations += 1
    return a + b

def show_info(name="Student", course="Python"):
    print("Name:", name, "| Course:", course)

while True:
    print("\n1.Fibonacci 2.Factorial 3.List sum 4.Binary search 5.Pipeline 6.Exit")
    ch = input("Choice: ")
    if ch == "1":
        n = int(input("Terms: "))
        print([fib(i) for i in range(n)])
    elif ch == "2":
        print("Factorial:", factorial(int(input("Number: "))))
    elif ch == "3":
        nums = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(nums))
    elif ch == "4":
        nums = sorted(map(int, input("Enter numbers: ").split()))
        target = int(input("Search value: "))
        print("Found" if search(nums, target) else "Not found")
    elif ch == "5":
        nums = list(map(int, input("Enter numbers: ").split()))
        clean = list(filter(lambda x: x >= 0, nums))
        evens = list(filter(lambda x: x % 2 == 0, clean))
        result = list(map(lambda x: x * x * 0.9, evens))
        print("Clean:", clean, "Evens:", evens, "Squared with 10% discount:", result)
        show_info(course="AIML")
        print("Add result:", add(5, b=3), "| Operations:", operations)
    elif ch == "6":
        break
    else:
        print("Invalid choice")
