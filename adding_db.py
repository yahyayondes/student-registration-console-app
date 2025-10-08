import sqlite3
from students import all_students

def add_to_database():
    con = sqlite3.connect("students.db")
    cur = con.cursor()
    cur.execute("""
                CREATE TABLE IF NOT EXISTS  students(
                id TEXT PRIMARY KEY, name TEXT, surname TEXT, phone TEXT, mail TEXT, birth_date TEXT
    )
    """)

    cur.execute("DELETE FROM students") 

    for id,info in all_students.items():
        cur.execute("INSERT OR REPLACE INTO students(id, name, surname, phone, mail, birth_date) VALUES (?,?,?,?,?,?)", 
                    (id, info['name'], info['surname'], info['phone'], info['mail'], info['birth_date']))

    con.commit()
    con.close()