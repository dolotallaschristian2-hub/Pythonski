while True:
    print("Student Record  Menu")
    print("-------------------------")
    print("1: Add Student Record")
    print("2: View Student Record")
    print("3: Exit")
    print("-------------------------")

    choice = input("Enter your Choice")

    if choice == "1":
        name = input("Enter Student Name")
        grade = input ("Enter Student Grade")
        with open ("records.txt", "a") as file:
            file.write(name + "," + grade + "\n")

            print("Student adn Grade are successfully saved")
    
    elif choice == "2":
        try:
            with open ("records.txt", "r") as file:
                print("\nSaved Student Records")
                for line in file:
                    print(line.strip())
        except FileNotFoundError:
            print("No Records Found Yet")

    elif choice == "3":
        print("Exiting the Program")
        break

    else:
        print("Invalid Choice")
