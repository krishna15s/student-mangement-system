students = {}

def add_student():
    roll = input("Enter your roll no :")
    if roll in students:
        print("student is already present")
    else:
        name = input("Enter name :")
        age = input("Enter age :")
        course = input("Enter course :")
        students[roll] = {"Name":name,"Age":age,"Course":course}
        print("Student added successfully!")


def view_student():
    if not students:
        print("No student record found")
    else:
        print("\n Student Records")
        print("-" * 40)
        for roll,details in students.items():
            print(f"Roll no : {roll}")
            print(f"Name : {details['Name']}")
            print(f"Age : {details['Age']}")
            print(f"Course : {details['Course']}")
            print("-" * 40)

def search_student():
    roll = input("Enter Roll number to search :")
    if roll in students:
        print(students[roll])
    else:
        print("Student not found")

def update_student():
    roll = input("Enter roll number to update")
    if roll in students:
        students[roll]["Name"] = input("Enter New Name: ")
        students[roll]["Age"] = input("Enter New Age: ")
        students[roll]["Course"] = input("Enter New Course: ")
        print("Student updated successfully!")
    else:
        print("Student not Found!")

def delete_student():
    roll = input("Enter the roll to delete :")
    if roll in students:
        del students[roll]
        print("Student deleted successfully!")
    else:
        print("Student not found!")

while True:
    print("\n=========Student Management System=========")
    print("1. Add Student")
    print("2. View Student")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choise = input("Enter your choise :")

    if choise == "1":
        add_student()
    elif choise == "2":
        view_student()
    elif choise == "3":
        search_student()
    elif choise == "4":
        update_student()
    elif choise == "5":
        delete_student()
    elif choise == "6":
        print("Thank you for using Student mangement system!")
        break
    else:
        print('Invalid choise! Try again later')    
