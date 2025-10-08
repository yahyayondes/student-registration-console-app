from students import all_students
from take_info import take_infos
import os 

def create_student_profile():
    take_infos()
    
    columns = ["ID" , "Name" , "Surname" , "Phone Number" ,"E-Mail" ,  "Birth Date(DD/MM/YYYY)"]

    max_len_id = max(len(columns[0]), max(len(k) for k in all_students.keys()))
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
    
