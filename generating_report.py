from students import all_students

def generate_report():
    if not all_students:
        return print("No student has registered yet.")
    
    while True:
        profile = input("Enter the student's ID whose infos are wanted to print:").strip()
        if profile == "" or not profile.isdecimal():
                print("Please enter a valid ID.")
        else: break

    if profile in all_students.keys():
        student = all_students[profile]
        print(f"Name:{student['name']}, Surname:{student['surname']}, Phone:{student['phone']}, Mail:{student['mail']}, Birth Date:{student['birth_date']}")
    
    else:
       print("STUDENT NOT FOUND!")