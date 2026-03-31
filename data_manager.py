import json
import uuid 

def read_all_data():
    try:
        with open("data.json", "r") as f:
            users = json.load(f)
    except Exception as e:
        users = []
    return users

def save_data(users: list):
    try:
        with open("data.json", "w") as f:
            json.dump(users, f, indent=4)
    except Exception as e:
        users = []
        return users
    
def read_all_projects():
    try:
        with open("projects.json", "r") as f:
            projects = json.load(f)
    except Exception as e:
        projects = []
    return projects

def save_projects(projects: list):
    try:
        with open("projects.json", "w") as f:
            json.dump(projects, f, indent=4)
    except Exception as e:
        projects = []
        return projects