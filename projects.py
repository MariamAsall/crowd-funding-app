import uuid
import provalidations 
from tabulate import tabulate
from data_manager import read_all_projects, save_projects


def create_project(owner_email):
    print("\nCreate New project:")
    title = input("Project Title: ")
    details = input("Details: ")
    
    target = provalidations.validate_target("Total Target (EGP): ")
    
    while True:
        start_date = provalidations.validate_date("Start Date (YYYY-MM-DD): ")
        end_date = provalidations.validate_date("End Date (YYYY-MM-DD): ")

        if start_date > end_date:
            print("Error: End date cannot be before the start date. Please enter dates again.")
        else:
            break 

    new_proj = {
        "id": str(uuid.uuid4()), 
        "title": title,
        "details": details,
        "target": target,
        "start_date": start_date,
        "end_date": end_date,
        "owner_email": owner_email
    }
    
    projects = read_all_projects()
    projects.append(new_proj)
    save_projects(projects)
    print("Project created successfully!")

def view_all_projects():
    projects = read_all_projects()
    if len(projects) == 0:
        print("\nNo projects found.")
        return
    
    table_data = []
    for p in projects:
        table_data.append([p['title'], p['target'], p['start_date'], p['end_date'], p['owner_email']])
        
    print("\n" + tabulate(table_data, headers=["Title", "Target (EGP)", "Start Date", "End Date", "Owner Email"], tablefmt="grid"))

def delete_project(owner_email):
    projects = read_all_projects()
    
    user_projects = []
    for p in projects:
        if p['owner_email'] == owner_email:
            user_projects.append(p)
    
    if len(user_projects) == 0:
        print("You have no projects to delete.")
        return

    table_data = []
    for idx, p in enumerate(user_projects):
        table_data.append([idx + 1, p['title'], p['end_date']])
        
    print("\n" + tabulate(table_data, headers=["#", "Title", "End Date"], tablefmt="grid"))
    
    choice_str = input("Enter the number of the project to delete: ")
    
    if choice_str.isdigit():
        choice = int(choice_str) - 1
        if 0 <= choice < len(user_projects):
            target_project = user_projects[choice]
            projects.remove(target_project)
            save_projects(projects)
            print(f"Project '{target_project['title']}' deleted.")
        else:
            print("Invalid selection.")
    else:
        print("Invalid input. Please enter a number.")

def search_by_date():
    search_date = provalidations.validate_date("Enter date to search (YYYY-MM-DD): ")
    projects = read_all_projects()
    
    results = []
    for p in projects:
        if p['start_date'] <= search_date and search_date <= p['end_date']:
            results.append(p)
    
    if len(results) == 0:
        print(f"\nNo active projects found for {search_date}.")
        return
        
    table_data = []
    for p in results:
        table_data.append([p['title'], p['target'],p['start_date'], p['end_date'], p['owner_email']])
        
    print("\n" + tabulate(table_data, headers=["Title", "Target (EGP)", "Start Date", "End Date", "Owner Email"], tablefmt="grid"))