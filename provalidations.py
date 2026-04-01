
import re
import datetime

def validate_date(prompt):
    pattern = r'^\d{4}-\d{2}-\d{2}$'
    while True:
        date_str = input(prompt)
            
        if re.fullmatch(pattern, date_str):
            return date_str
            
        print("Error: Invalid date format. Please use YYYY-MM-DD.")

def validate_target(prompt):
    while True:
        target = input(prompt)
        if target.isdigit() and int(target) > 0:
            return target
        print("Error: Target must be a valid positive number.")