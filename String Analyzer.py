def string_analyzer():
    print("===== STRING ANALYZER =====")

    text = input("Enter a string: ")

    print("\nChoose an operation:")
    print("1. Reverse String")
    print("2. Count Vowels")
    print("3. Count Words")
    print("4. Check Palindrome")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print("Reversed String:", text[::-1])

    elif choice == "2":
        vowels = "aeiouAEIOU"
        count = 0

        for letter in text:
            if letter in vowels:
                count += 1

        print("Number of vowels:", count)

    elif choice == "3":
        words = text.split()
        print("Number of words:", len(words))

    elif choice == "4":
        if text == text[::-1]:
            print("It is a Palindrome.")
        else:
            print("It is NOT a Palindrome.")

    else:
        print("Invalid Choice!")


string_analyzer()