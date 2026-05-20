#Create a CLI app which allows you to add or view tasks
path = r"C:\Users\aarya\OneDrive\Desktop\programming\Python\Mini projects\Task Manager app1.txt"

def add_task_dict(task):
    key = input("Enter name of task: ")
    value = input("Enter task details: ")
    task[key] = value
    return task

def add_task_file(task):
    with open(path,"a") as f:
        for key in task:
            f.write(key + " : "+ str(task[key])+"\n")


  
def delete_task():
    new_task = {}
    with open(path,"r") as f:
        n = input("Enter task you want to delete: ")
        for line in f:
            k,v = line.split(" : ")
            if k != n:
                new_task[k] = v.strip()
    
    
    with open(path,"w") as f:
        for k in new_task:
            f.write(k + " : "+ str(new_task[k])+"\n")
    
    with open(path,"r") as f:
        print("Updated tasks: ")
        print(f.read())
  
n = int(input("Would you like to '\n' 1.Add a task '\n' 2.View all tasks '\n' 3.Delete a task \n' 4.Exit \n' Enter your choice: "))
if n==1 or n==2 or n==3 or n==4:
    True
else:
    False

while True:
    if n == 1:
        task = {}
        while True:
            ans = input("Would you like to enter a task: (y/n): ")
            if ans.lower() == 'y':
                task = add_task_dict(task)

        
            elif ans.lower() == 'n':
                add_task_file(task)
                break

            else:
                print("Pls enter valid choice.")

    elif n == 2:
        with open(path,"r") as f:
            print(f.read())

    elif n == 3:
        with open(path,"r") as f:
            print(f.read()) #f.seek no longer required as files starts from 0 inside the function

        delete_task()

    else:
        print("Program ended.")
        break

    n = int(input("Would you like to '\n' 1.Add a task '\n' 2.View all tasks '\n' 3.Delete a task \n' 4.Exit \n' Enter your choice: "))

