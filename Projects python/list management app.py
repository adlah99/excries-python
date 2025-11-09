# -To-Do
# load existing items
# create a new item 
# list items
# mark item as complete
# save items
# import tkinter as tk 
# from tkinter import *
import json
# class ToDo:
#     def __init__(self, master):
#         self.master=master
#         self.master.title("To-Do Management")
#         self.master.geometry("300x400")
#         self.


file_name="c:/Users/WAFAco/Desktop/vs code/Projects python/todo.json" 
def load_tasks():
    try:
        with open(file_name,"r") as f:
            data=json.load(f)
            return data
    except:
        return {"tasks":[]}
    
def save_tasks(tasks):
    try:
        with open(file_name,"w") as f:
            
            json.dump(tasks,f,indent=4)
    except:
        print("Failed to save the tasks")
def view_tasks(tasks):
    task_list=tasks["tasks"] # [{},{},{}]

    if len(task_list)==0:
        print("no task to display")
    else:
        for i,task in enumerate(task_list):
            status="[completed]" if task['completed'] else "[pending]"
            print(f"{i+1}- {task['task']} | {status}" )

def mark_tasks_complete(tasks):
    view_tasks(tasks)
    
    try:
        task_num=int(input("Enter the number task your mark complete:").strip())
        if 1 <= task_num <= len(tasks):
            tasks["tasks"][task_num-1]["completed"]=True
            save_tasks(tasks)
            print("mark task complete")
        else:
            print("Invalid number task")
    except:
        print("enter a valid number")
def create_task(tasks):
    # get task from user
    task=input("Enter your tasks:").strip()
    if task:
        tasks["tasks"].append({"task":task,"completed":False})
        save_tasks(tasks)
        print("task added")
    else:
        print("should you enter task?")
    # define task status
    # task_info ={"task":task, "completed":False}
    






def main():
    # save_tasks({"tasks":["saved task"]})
    tasks=load_tasks() # { "tasks":[]}

    while True:
        print("\nTo-Do List Manager")
        print("1- View Tasks")
        print("2- Add Tasks")
        
        print("3- completed tasks")
        print("4- Exit")
        choice=input("Enter your choice:").strip().lower()
        if choice =='1':
            view_tasks(tasks)
        elif choice=='2':
            create_task(tasks) # {"tasks":[{"task":desrption , "completed":false\true}]}
        
        elif choice=='3':
            mark_tasks_complete(tasks)
        elif choice=='4':
            break
        else:
            print("Invalid choice")
lst=main()
print(lst)