project_tasks = {"task 1":70
                 ,"task 2":100,
                 "task 3":65,
                 "task 4":33,
                 "task 5":100}

def remove(tasks):
    nb=0
    for task in list(tasks):
        if tasks[task]==100:
            tasks.pop(task)
            nb+=1
    return nb



nb_tc= remove(project_tasks)
print(f"{nb_tc} tasks completed")
print("Tasks in progress:")
# for task in project_tasks:
#     print(task,":",project_tasks[task])

for task,progress in project_tasks.items():
    print(task,":",progress)
