# Name: Priyanshu Mishra | ERP: 11048 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate():
    try:
        print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Sqrt 7.Log 8.Sin")
        ch = int(input("Choice: "))
        if ch in (1, 2, 3, 4, 5):
            a, b = float(input("First number: ")), float(input("Second number: "))
            if ch == 1: result = a + b
            elif ch == 2: result = a - b
            elif ch == 3: result = a * b
            elif ch == 4: result = a / b
            else: result = a ** b
        elif ch == 6:
            a = float(input("Number: "))
            if a < 0: raise NegativeSqrtError("Cannot find square root of negative number")
            result = math.sqrt(a)
        elif ch == 7:
            a = float(input("Number: "))
            result = math.log(a)
        elif ch == 8:
            a = float(input("Angle in degrees: "))
            result = math.sin(math.radians(a))
        else:
            print("Invalid choice")
            return
    except ValueError:
        print("Error: enter numeric values.")
    except ZeroDivisionError:
        print("Error: division by zero.")
    except OverflowError:
        print("Error: result is too large.")
    except (NegativeSqrtError, ValueError) as e:
        print("Error:", e)
    except Exception as e:
        print("Error:", e)
    else:
        print("Result:", result)
        history.append((ch, result))
    finally:
        print("Calculation attempt completed.")

while True:
    calculate()
    if input("Continue? (y/n): ").lower() != "y":
        break
print("Valid calculation history:", history)
