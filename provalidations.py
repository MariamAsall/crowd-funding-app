
import re
import datetime


def validate_date(prompt):
    while True:
        date_str = input(prompt)
        try:
            valid_date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
            return valid_date.strftime("%Y-%m-%d")
        except Exception as e:
            print("Error: Invalid format. Please use YYYY-MM-DD (with dashes).")

def validate_target(prompt):
    while True:
        target = input(prompt)
        if target.isdigit() and int(target) > 0:
            return target
        print("Error: Target must be a valid positive number.")