from students import all_students
from adding_db import add_to_database
import os

def update_profile():
    if not all_students:
        return print("No student has registered yet.")
    while True:
        profile = input("Enter the student's ID whose infos are wanted to update:").strip()
        if profile == "" or not profile.isdecimal():
                print("Please enter a valid ID.")
        else: break

    if profile in all_students.keys():
        student = all_students[profile]

        print(f"Current informations: Name:{student['name']}, Surname:{student['surname']}, Phone:{student['phone']}, Mail:{student['mail']}, Birth Date:{student['birth_date']}")

        while True:
            name = input("Enter new name(You can leave blank if you do not want to change):").strip().upper()
            if name:
                if not all(part.isalpha() for part in name.split(" ")):
                    print("Name label should only consist alphabetic values.")
                else: 
                    student['name'] = name
                    break
            else: break

        while True:
            surname = input("Enter new surname(You can leave blank if you do not want to change):").strip().upper()
            if surname:
                if not surname.isalpha():
                    print("Surname label should only consist alphabetic values.")
                else: 
                    student['surname'] = surname
                    break
            else: break
 
        while True: 
            phone = input("Enter new phone number(You can leave blank if you do not want to change):").strip()
            if phone:
                if not phone.isdigit():
                    print("Phone number label should only consist integer values.")
                else: 
                    student['phone'] = phone 
                    break
            else: break
                
        
        while True:            
            mail = input("Enter new mail adress(You can leave blank if you do not want to change):").strip().lower()
            if mail:
                if not mail.endswith("@itu.edu.tr"):
                    print("Please enter your edu mail.")
                else: 
                    student['mail'] = mail
                    break
            else: break

        birth_date = input("Enter new birth date(You can leave blank if you do not want to change):").strip()
        if birth_date:
            student['birth_date'] = birth_date


        all_students[profile] = student
        
        add_to_database()

        if profile in all_students.keys():
            try:
                f = open("students.txt", "r" , encoding="utf-8")
                lines = f.readlines()
                f.close()

                new_lines = []

                for line in lines:
                    if profile not in line:
                        new_lines.append(line)

                f = open("students.txt", "w", encoding = "utf-8")
                f.writelines(new_lines)
                f.close()
        
            except FileNotFoundError:
                print("TXT FILE COULD NOT FOUND")

        else:
            print("STUDENT NOT FOUND")

        try:
            columns = ["ID" , "Name" , "Surname" , "Phone Number" ,"E-Mail" ,  "Birth Date(DD/MM/YYYY)"]

            max_len_id = max(len(columns[0]), max(len(str(k)) for k in all_students.keys()))
            max_len_name = max(len(columns[1]), max(len(v["name"]) for v in all_students.values()))
            max_len_surname = max(len(columns[2]), max(len(v["surname"]) for v in all_students.values()))
            max_len_phone = max(len(columns[3]), max(len(v["phone"]) for v in all_students.values()))
            max_len_mail = max(len(columns[4]), max(len(v["mail"]) for v in all_students.values()))
            max_len_birthdate = max(len(columns[5]), max(len(v["birth_date"]) for v in all_students.values()))

            with open("students.txt" , "w", encoding="utf-8") as f:
                
                if not os.path.exists("students.txt") or os.stat("students.txt").st_size == 0: 
                    f.write(f"{columns[0]:^{max_len_id}} {columns[1]:^{max_len_name}} {columns[2]:^{max_len_surname}} {columns[3]:^{max_len_phone}} {columns[4]:^{max_len_mail}} {columns[5]:^{max_len_birthdate}}" + "\n")
                    f.write("-" * (max_len_id + max_len_name + max_len_surname + max_len_phone + max_len_birthdate + max_len_mail + 10) + "\n")
            
                for id,info in all_students.items():
                    f.write(f"{id:^{max_len_id}} {info['name']:^{max_len_name}} {info['surname']:^{max_len_surname}} {info['phone']:^{max_len_phone}} {info['mail']:^{max_len_mail}} {info['birth_date'] :^{max_len_birthdate}}" + "\n")
        
            print("Student profile updated successfully.")

        except FileNotFoundError:
            print("TXT file could not be found.")

    else:
        print("STUDENT NOT FOUND!")