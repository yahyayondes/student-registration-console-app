from students import all_students
from adding_db import add_to_database

def take_infos():
    print("Enter the student's infos for adding. ")
    while True:
        id = str(input("Enter the student's ID:")).strip()
        if id in all_students.keys():
            print("There is already a student has this ID.")
        else:
            if id == "" or not id.isdecimal():
                print("ID label cannot be empty and it should consist only integers.")
            else: break

    while True:
        name = input("Name: ").strip().upper() 
        if name == "" or not all(part.isalpha() for part in name.split(" ")):
            print("Name label cannot be empty and it should consist only alphabetic values.")
        else: break

    while True:
        surname = input("Surname: ").strip().upper()
        if surname == "" or not surname.isalpha():
            print("Surname label cannot be empty and it should consist only alphabetic values.")
        else: break

    while True:
        phone = input("Phone number: ").strip()
        if phone == "" or not phone.isdecimal():
            print("Phone number label cannot be empty and it should consist only integers.")
        else: break
        
    while True:
        mail = input("Mail: ").strip().lower()
        if mail == "" or not mail.endswith("@itu.edu.tr") or len(list(filter(None,mail.split("@")))) != 2:
            print("Mail label cannot be empty and you should enter your valid edu mail.")
        else: 
            break
        
    while True:
        birth_date = input("Birth date(dd/mm/yyyy): ").strip()
        if birth_date == "":
            print("Birth date label cannot be empty.")
        else: break
        
    all_students[id] = {
            "name" : name,
            "surname" : surname,
            "phone" : phone,
            "mail" : mail,
            "birth_date" : birth_date,
        }
    
    add_to_database()

    print("Student Profile Registered")