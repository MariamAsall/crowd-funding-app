import re

def name(msg):
    while True:
        name = input(msg)
        if name.isalpha():
            return name
        print("Error: Name must only contain letters.")

def email():
    pattern = r'[A-Za-z0-9]+@[\w]+\.[\w]+'
    while True:
        email = input("Enter your email: ")
        if re.fullmatch(pattern, email):
            return email
        print("Error: Invalid email format.")

def phone():
    while True:
        phone = input("Enter mobile phone: ")
        if phone.isdigit() and len(phone) == 11 and phone.startswith("01"):
            return phone
        print("Error: Invalid Egyptian phone number.")

def get_password():
    while True:
        password = input("Enter password: ")
        confirm_password = input("Confirm password: ")
        
        if password == confirm_password and password != "":
            return password
        print("Error: Passwords do not match or are empty.")