import os
import sqlite3
from students import all_students


def load_students_from_txt():
    if not os.path.exists("students.txt"):
        return 

    f = open("students.txt", "r", encoding="utf-8")
    lines = f.readlines()
    f.close()

    if len(lines) <= 2:
        return  

    for line in lines[2:]:  
        parts = line.strip().split()
        if len(parts) >= 6:
            id = str(parts[0]).strip()
            if len(parts) == 6:
                name = parts[1]
                surname = parts[2]
                phone = parts[3]
                mail = parts[4]
                birth_date = parts[5]
                all_students[id] = {
                    "name": name,
                    "surname": surname,
                    "phone": phone,
                    "mail": mail,
                    "birth_date": birth_date
                }

            elif len(parts) == 7:
                name = parts[1] + " " + parts[2]
                surname = parts[3]
                phone = parts[4]
                mail = parts[5]
                birth_date = parts[6]
                all_students[id] = {
                    "name": name,
                    "surname": surname,
                    "phone": phone,
                    "mail": mail,
                    "birth_date": birth_date
                }

    con = sqlite3.connect("students.db")
    cur = con.cursor()
    cur.execute("""
                CREATE TABLE IF NOT EXISTS  students(
                id TEXT PRIMARY KEY, name TEXT, surname TEXT, phone TEXT, mail TEXT, birth_date TEXT
    )
    """)

    for id,info in all_students.items():
        cur.execute("INSERT OR REPLACE INTO students(id, name, surname, phone, mail, birth_date) VALUES (?,?,?,?,?,?)", 
                    (id, info['name'], info['surname'], info['phone'], info['mail'], info['birth_date']))

    con.commit()
    con.close()