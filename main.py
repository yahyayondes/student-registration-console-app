from create_profile import create_student_profile
from deleting_student import delete_student
from updating_profile import update_profile
from generating_report import generate_report
from printing_infos import print_infos
from load_students import load_students_from_txt

def main():
    while True:
            choice  = input("\n1.ADD NEW STUDENT\n" \
            "2.DELETE STUDENT PROFILE\n" \
            "3.UPDATE STUDENT PROFILE\n" \
            "4.GENERATE A STUDENT REPORT\n" \
            "5.LIST ALL OF THE STUDENTS\n"
            "Q.QUIT\n" \
            "PLEASE SELECT THE ACTION YOU WANT TO PERFORM: ").strip()
            
            #ascii kodları => q : 113 , Q : 81 , 1 : 49 , 2 : 50 , 3 : 51 , 4 : 52 , 5 : 53 , m : 109
            if len(choice) != 1:
                print("PLEASE ENTER VALID VALUE.")
                continue
            
            if  ord(choice) == 81 or ord(choice) == 113:
                print("SUCCESFULLY QUITTED!")
                break   

            if ord(choice) == 49:
                create_student_profile()

            elif ord(choice) == 50:
                delete_student()

            elif ord(choice) == 51: 
                update_profile()

            elif ord(choice) == 52:
                generate_report()

            elif ord(choice) == 53:
                print_infos() 

            else:
                print("SELECT FOR A VALID PROCESS! TRY AGAIN!")

load_students_from_txt()
main()
