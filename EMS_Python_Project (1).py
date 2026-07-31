# ==========================================================
#               Employee Management System
# ==========================================================


emps = {}

choices = '''
1. Add Employee
2. Search Employee
3. Remove Employee
4. Display All Employees
5. Exit
'''

while True:

    user_ip = int(input(choices))

    match user_ip:

        case 1: # ADD Record
            while True:
                u_id = input("Enter the uid: ")
                name = input("Enter name of the employee: ")
                emps[u_id] = name 
                print(f"Record for user id {u_id} created sucessfully. ")
                more = input(f"Add more records?\nY/N: ")
                if more.lower() != 'y':
                    break

        case 2:
            u_id = input("Enter user id: ")
            if u_id in emps:
                print(emps[u_id])
            else:
                print("User not Found...")

        case 3:
            u_id = input("Enter user id to remove: ")
            del emps[u_id]
            print("User removed successfully ✔")

        case 4:
            print(emps)

        case 5:
            break

        case _:
            print("Invalid Choice!")


