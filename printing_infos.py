def print_infos():
    try:    
        with open("students.txt" , "r" , encoding="utf-8") as f:
            lines = f.readlines()

            if not lines[2:]:
                print("STUDENT LIST IS EMPTY!")
            
            else:    
                for line in lines:
                    print(line.strip())
    except FileNotFoundError:
        print("No student has registered yet.")