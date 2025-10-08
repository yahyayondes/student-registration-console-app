from students import all_students
import sqlite3

def delete_student():
    if not all_students:
        return print("No student has registered yet.")
    
    while True:
            profile = input("Enter the student's ID whose infos are wanted to delete:").strip()
            if profile == "" or not profile.isdecimal():
                    print("Please enter a valid ID.")
            else: break    
    
    if profile in all_students.keys():
        deleted_student = all_students.pop(profile) 
        print("STUDENT '"+ deleted_student["name"] + " " + deleted_student["surname"] +"' DELETED")    
    
        try:
            f = open("students.txt", "r" , encoding="utf-8")
            lines = f.readlines()
            f.close()

            new_lines = []

            for line in lines:
                parts = line.strip().split()
                if parts:
                    id_inline = parts[0]
                    if id_inline != profile:
                        new_lines.append(line) 

            f = open("students.txt", "w", encoding = "utf-8") 
            f.writelines(new_lines)
            f.close()
        
        except FileNotFoundError:
            print("TXT FILE COULD NOT FOUND")

        con = sqlite3.connect("students.db")
        cur = con.cursor()
        cur.execute("DELETE FROM students WHERE id = ?", (profile,))

        con.commit()
        con.close()

    else:
        print("STUDENT NOT FOUND")