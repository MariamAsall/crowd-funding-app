import data_manager
import revalidation 
import uuid

def register():
    print("\nRegisteration Form:")
    
    first_name = revalidation.name("Enter First Name: ")
    last_name = revalidation.name("Enter Last Name: ")
    email = revalidation.email()
    password = revalidation.get_password()
    phone = revalidation.phone()
    users = data_manager.read_all_data()
    
    for user in users:
        if user["email"] == email:
            print("Error: This email is already registered!")
            return 
            
    new_user = {
        "id": str(uuid.uuid4()), 
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "password": password,
        "phone": phone
    }
    
    users.append(new_user)
    
    data_manager.save_data(users) 
    print(f"User {first_name} registered successfully.")