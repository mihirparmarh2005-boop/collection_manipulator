print("Welcome to the Student Collection Organizer!")

print("Select an option:\n")
print("1. Add student")
print("2. Display all students")
print("3. update Student Information")
print("4. Delete student")
print("5. Display Subject offered")
print("6. Exit")

students = {}

while True:
    choice=int(input("Enter your choice: "))
    if choice == 1:
        print("Enter student details:")
        S_id=input("Student ID: ")
        name=input("Name: ")
        age=int(input("Age: "))
        grade=input("Grade: ")
        date_of_birth=input("Date of Birth (YYYY-MM-DD): ")
        subject=input("Subject (comma-separated): ")

        students[S_id] = {
            "Name": name,  
            "Age": age,
            "Grade": grade,
            "Date of Birth": date_of_birth,
            "Subject": subject
        }
        
        print("Student added successfully!\n")
    elif choice == 2:
        print("-----Displaying all students-----")
        if not students:
            print("\nNo students in the collection.\n")
        else:                       
            print("\nStudent Collection:")
            for S_id, details in students.items():
                print(f"ID: {S_id}, Name: {details['Name']}, Age: {details['Age']}, Grade: {details['Grade']}, Date of Birth: {details['Date of Birth']}, Subject: {details['Subject']}")
            print()

    elif choice == 3:
        S_id=input("Enter the Student ID to update: ")
        if S_id in students:
            students[S_id]["Grade"] = input("Enter new grade: ")
            print("Information updated!")
        else:
            print("Student ID not found.\n")

    elif choice == 4:
        S_id=input("Enter the Student ID to delete:")
        if S_id in students:
            del students[S_id]
            print("Student deleted!")
        else:
            print("Student ID not found.\n")


    elif choice == 5:
        print("Subjects Offered: Math, Science, English\n")
    
    elif choice == 6:
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")