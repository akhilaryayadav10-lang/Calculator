
import statistics
import math

print(" COMPLETE PYTHON CALCULATOR ")

print("""
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Floor Division (//)
6. Modulus (%)
7. Power (**)
8. Mean
9. Median
10. Mode
11. Average
12. Range
13. Variance
14. Standard Deviation
15. Minimum
16. Maximum
17. Sum
18. Count
""")

ch = "1"

while ch != "0":

    try:
        choice = int(input("Enter your choice (1-18): "))

        if choice in range(1, 8):

            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                print("Addition =", a + b)
            elif choice == 2:
                print("Subtraction =", a - b)
            elif choice == 3:
                print("Multiplication =", a * b)
            elif choice == 4:
                print("Division =", a / b)
            elif choice == 5:
                print("Floor Division =", a // b)
            elif choice == 6:
                print("Modulus =", a % b)
            elif choice == 7:
                print("Power =", a ** b)

        elif choice in range(8, 19):

            data = list(map(float, input(
                "Enter numbers separated by spaces: "
            ).split()))

            if len(data) == 0:
                print("Please enter numbers!")

            elif choice == 8:
                print("Mean =", statistics.mean(data))
            elif choice == 9:
                print("Median =", statistics.median(data))
            elif choice == 10:
                print("Mode =", statistics.multimode(data))
            elif choice == 11:
                print("Average =", sum(data) / len(data))
            elif choice == 12:
                print("Range =", int(max(data) - min(data)))
            elif choice == 13:
                print("Variance =", statistics.variance(data) if len(data) > 1 else "Need 2 numbers")
            elif choice == 14:
                print("Standard Deviation =", statistics.stdev(data) if len(data) > 1 else "Need 2 numbers")
            elif choice == 15:
                print("Minimum =", min(data))
            elif choice == 16:
                print("Maximum =", max(data))
            elif choice == 17:
                print("Sum =", sum(data))
            elif choice == 18:
                print("Count =", len(data))

        else:
            print("Invalid Choice")

    except ValueError:
        print("Please enter a valid number!")

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    

    ch = input("Do you want to continue? Enter (1) | Exit (0): ")
    print("thank you")