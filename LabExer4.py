import os
doc_path = os.path.expanduser('~/Documents')

if not os.path.exists(doc_path):
    os.makedirs(doc_path)
with open("student.txt", "a") as file:
    pass
while True:
    try:
        choice = int(input('''
1. Register Student
2. Open Student Records
3. Exit
Enter: '''))
        if choice == 1:
            while True:
                try: 
                    stud = int(input("Student No.: "))
                except ValueError:
                    print("Invalid input. Please enter a numeric student number.")
                    continue  
                try:
                    Lname = input("Last Name: ").capitalize()
                    Fname = input("First Name: ").capitalize()
                    Minit = input("Middle Initial: ").capitalize()
                except ValueError:
                    print("Invalid input. Please enter valid names.")
                    continue
                try:
                    Program = input("Program: ").upper()
                except ValueError:
                    print("Invalid input. Please enter a valid program.")
                    continue
                try:
                    age = input("Age: ")
                except ValueError:
                    print("Invalid input. Please enter a numeric age.")
                    continue
                try:
                    gen = input("Gender: ").capitalize()
                except ValueError:
                    print("Invalid input. Please enter a valid gender.")
                    continue
                try:
                    bday = input("Birthday: ")
                except ValueError:
                    print("Invalid input. Please enter a valid birthday.")
                    continue
                try:
                    cont = input("Contact No.: ")
                    with open("student.txt", "a") as file:
                        file.write(f"\nStudent No.: {stud}\nLast Name: {Lname}\nFirst Name: {Fname}\nMiddle Initial: {Minit}\nProgram: {Program}\nAge: {age}\nGender: {gen}\nBirthday: {bday}\nContact No.: {cont}\n")
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid contact number.")
                    continue
        elif choice == 2:
            try:
                no = int(input("Enter student no: "))
                with open("student.txt", "r") as file:
                    lines = file.readlines()
                    x = False
                    record = []

                    for line in lines:
                        if f"Student No.: {no}" in line:
                            x = True
                            record.append(line)
                        elif x and line.strip() != "":
                            record.append(line)
                        elif x and line.strip() == "":
                            break  # End of this student's record

                    if x:
                        print("\n--- Student Record ---")
                        print("".join(record))
                    else:
                        print(f"No record found for Student No.: {no}")
            except FileNotFoundError:
                print("Error: 'student.txt' file not found.")
        elif choice == 3:
            print("Exiting the program.")
            break
        else:
            raise ValueError("Invalid choice. Please enter 1, 2, or 3.")
    except ValueError:
        print("Invalid choice. Please enter 1, 2, or 3.")
        continue
        