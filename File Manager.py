def write_file():
    text = input("Enter text to save: ")

    file = open("notes.txt", "w")
    file.write(text)
    file.close()

    print("Data saved successfully!")


def read_file():
    file = open("notes.txt", "r")
    print("\nFile Content:\n")
    print(file.read())
    file.close()


def append_file():
    text = input("Enter more text: ")

    file = open("notes.txt", "a")
    file.write("\n" + text)
    file.close()

    print("Data added successfully!")


while True:
    print("\n===== FILE MANAGER =====")
    print("1. Write to File")
    print("2. Read File")
    print("3. Append to File")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        write_file()

    elif choice == "2":
        read_file()

    elif choice == "3":
        append_file()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid Choice!")