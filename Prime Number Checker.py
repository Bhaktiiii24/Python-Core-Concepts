def prime_checker():
    print("===== PRIME NUMBER CHECKER =====")

    number = int(input("Enter a number: "))

    if number < 2:
        print(f"{number} is NOT a Prime Number.")
        return

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            print(f"{number} is NOT a Prime Number.")
            return

    print(f"{number} is a Prime Number.")


prime_checker()