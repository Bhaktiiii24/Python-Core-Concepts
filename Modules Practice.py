import math
import random
import datetime


def modules_practice():
    print("===== MODULES PRACTICE =====")

    print("\n1. Square Root")
    print("2. Random Number")
    print("3. Current Date & Time")

    choice = input("\nEnter your choice (1-3): ")

    if choice == "1":
        number = float(input("Enter a number: "))
        print("Square Root =", math.sqrt(number))

    elif choice == "2":
        print("Random Number =", random.randint(1, 100))

    elif choice == "3":
        now = datetime.datetime.now()
        print("Current Date & Time:", now)

    else:
        print("Invalid Choice!")


modules_practice()