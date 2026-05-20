#Create a CLI app which allows you to add or view tasks
path = r"C:\Users\aarya\OneDrive\Desktop\programming\Python\Mini projects\Task Manager app1.txt"

def add_task_dict(task):
    key = input("Enter name of task: ")
    value = input("Enter task details: ")
    days = int(input("Enter days till deadline: "))
    task[key] = {
        'details': value,
        'days': days
    }
    task = dict(sorted(task.items(), key = lambda x: x[1]['days']))
    return task

def add_task_file(task):
    with open(path,"a") as f:
        for key in task:
            value = task[key]
            f.write( key + " : " + str(value['details']) + " : " + str(value['days']) + "\n")
        

def final_sort():
    task = {}
    with open(path,"r") as f:
        for line in f:
            parts = line.strip().split(" : ")
            if len(parts) ==3:
                k,v,d = parts
                task[k] = {
                    'details': v.strip(),
                    'days': int(d.strip().split()[0])
                }

    task = dict(sorted(task.items(), key = lambda x: x[1]['days']))
    with open(path,"w") as f:
        for k in task:
            f.write(k + " : "+ str(task[k]['details']) + " : " + str(task[k]['days']) + " Day(s) till due" + "\n")
  
def delete_task():
    new_task = {}
    with open(path,"r") as f:
        n = input("Enter task you want to delete: ")
        for line in f:
            k,v,d = line.split(" : ")
            if k != n:
                new_task[k] = {
                    'details': v.strip(),
                    'days': int(d.strip().split()[0])
                }  
    
    with open(path,"w") as f:
        for k in new_task:
            f.write(k + " : "+ str(new_task[k]['details'])+" : "+ str(new_task[k]['days']) + " Day(s) till due" + "\n")
    
    with open(path,"r") as f:
        print("Updated tasks: ")
        print(f.read())
  

def search_task():
    with open(path,"r") as f:
        n = input("Enter a keyword from task: ")
        for line in f:
            if n in line:
                print(line)
            

n = int(input("Would you like to '\n' 1.Add a task '\n' 2.View all tasks '\n' 3.Delete a task \n' 4.Search for a task \n' 5.Exit \n' Enter your choice: "))
print()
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
                final_sort()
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

    elif n == 4:
        search_task()

    else:
        print("Program ended.")
        break

    n = int(input("Would you like to '\n' 1.Add a task '\n' 2.View all tasks '\n' 3.Delete a task \n' 4.Search for a task \n' 5.Exit \n' Enter your choice: "))

