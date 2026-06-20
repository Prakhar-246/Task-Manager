import json
from pathlib import Path
from datetime import datetime

database = "task_manager.json"
data = {"tasks" : []}

if Path(database).exists():
    with open(database, "r") as fs:
        content = fs.read()
        if content:
            data = json.loads(content)

def save():
    with open(database, "w") as fs:
        json.dump(data,fs,indent=4)



class Task ():
    def add_task (self):
        id = input("Please enter a unique task id: ")
        description = input("Enter short description: ")
        name = input("Name of task: ")
        status = "Todo"
        current_now = datetime.now()
        current_now = str(current_now)
        updation_time = 0
        data['tasks'].append({
            'id' : id,
            'description' : description,
            'name' : name,
            'status' : status,
            "creation_time" : current_now,
            'updation_time' : updation_time
        })

        save()
        print("Task added successfully")

    def update_task(self):
        id = input("Enter Task Id to update the task: ")
        for i in data['tasks']:
            if i['id'] == id:
                print(f"\nTask Name: {i['name']}")
                print(f"\nEnter section that you want to update\nPress 1 to update description\nPress 2 to update name\nPress 3 to update status")
                user = int(input("Enter a number"))
                updation_time = datetime.now()
                updation_time = str(updation_time)
                if user == 1:
                    description = input("Write a new description")
                    i['description'] = description
                    i['updation_time'] = updation_time
                    print("Description updated")
                    save()
                    return
                elif user == 2:
                    name = input("Enter a new name")
                    i['name'] = name
                    i['updation_time'] = updation_time
                    print("Name updated")
                    save()
                    return
                elif user == 3:
                    print(f"You have 3 option to update status: todo, in-prgress, completed \nPress 1 for todo\nPress 2 for in-progress\nPress 3 for completed")
                    us_status = int(input("Enter a number: "))
                    if us_status == 1:
                        i['status'] = "Todo"
                        i['updation_time'] = updation_time
                    elif us_status == 2 :
                        i['status'] = "In-Progress"
                        i['updation_time'] = updation_time
                    elif us_status == 3 :
                        i['status'] = "Completed"
                        i['updation_time'] = updation_time
                    print("Status updated")
                    save()
                    return
    
    def delete_task(self):
        id = input("Enter id to delete a task: ")
        for task in data['tasks']:
            if task['id'] == id:
                print(f"Task found: {task['name']}")
                data['tasks'].remove(task)
                save()
                print("Task deleted successfully")
                return
            print("Task not found")
    
    def list_task(self):
        for task in data['tasks']:
            print(task)

    def list_status(self):
        user = int(input(f"Press 1 to get todo tasks\nPress 2 to get in-progress tasks\nPress 3 to get completed tasks"))
        for task in data['tasks']:
            if user == 1:
                if task['status'] == 'Todo':
                    print(task['name'])
            elif user == 2:
                if task['status'] == 'In-Progress':
                    print(task['name'])
            elif user == 3:
                if task['status'] == 'Completed':
                    print(task['name'])



newTask = Task()
updateTask = Task()
deleteTask = Task()
listTask = Task()
listStatus = Task()

print("Press 1 to add a task: ")
print("Press 2 to Update a task: ")
print("Press 3 to delete a task: ")
print("Press 4 to show all task")
print("Press 5 to get tasks by status")
user = int(input("Enter a number: "))

if user == 1:
    newTask.add_task()
elif user == 2:
    updateTask.update_task()
elif user == 3:
    deleteTask.delete_task()
elif user == 4:
    listTask.list_task()
elif user == 5:
    listStatus.list_status()