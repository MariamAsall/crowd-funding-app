from data_manager import read_all_data

def login():
    email = input("Email: ")
    password = input("Password: ")
    
    allusers = read_all_data()
    
    for user in allusers:
        if user["email"] == email and user["password"] == password:
            print(f"Login successful! Welcome, {user['first_name']}.")    
            return user['email'] 
    print("Error: Invalid email or password.")
    return None