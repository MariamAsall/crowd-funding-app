import registeration
import login
import projects

def project_menu(user_email):
    while True:
        print("1. Create Project")
        print("2. View All Projects")
        print("3. Delete My Project")
        print("4. Search by Date")
        print("5. Logout")
        
        choice = input("Select an option: ")
        
        if choice == '1':
            projects.create_project(user_email)
        elif choice == '2':
            projects.view_all_projects()
        elif choice == '3':
            projects.delete_project(user_email)
        elif choice == '4':
            projects.search_by_date()
        elif choice == '5':
            break
        else:
            print("Invalid choice.")

def main():
    while True:
        print("CROWD FUNDING APP : ")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input("Enter your choice : ")
        
        if choice == '1':
            registeration.register() 
            
        elif choice == '2':
            user_email = login.login()
            if user_email:  
                project_menu(user_email)
                
        elif choice == '3':
            print("Exit")
            break
            
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == '__main__':
    main()