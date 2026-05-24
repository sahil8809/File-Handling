

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        with open("students.txt", "a") as file:        
            name = input("Enter student name: ")
            marks = input("Enter marks: ")
            file.write(name + " - " + marks + "\n")
            print(f"Data of {name} saved!")
            print(60*"-")


    elif choice == "2":
        try:
            with open("students.txt", "r") as file:
                print("\nStudent Records:\n")
                for line in file:
                    print(line.strip())
                    # print(line)
        except FileNotFoundError:
            print("No records found!")
        

    else:
        print("Invalid choice!")