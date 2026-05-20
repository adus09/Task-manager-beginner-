#Create a CLI app which allows you to add or view tasks

task = {}

n = int(input("Would you like to '\n' 1.Add a task '\n' 2.View all tasks '\n' 3.Delete a task \n' Enter your choice: "))

if n == 1:
    f = open(r"C:\Users\aarya\OneDrive\Desktop\programming\Python\Mini projects\Task Manager app1.txt","a")
    while True:
        ans = input("Would you like to enter a task: (y/n): ")
        if ans.lower() == 'n':
            f = open(r"C:\Users\aarya\OneDrive\Desktop\programming\Python\Mini projects\Task Manager app1.txt","a")
            for key in task:
                f.write(key + " : "+ str(task[key])+"\n")
            f.close()
            break
        
        elif ans.lower() == 'y':
            key = input("Enter name of task: ")
            value = input("Enter task details: ")
            task[key] = value

        else:
            print("Pls enter valid choice.")

    f.close()

elif n == 2:
    f = open(r"C:\Users\aarya\OneDrive\Desktop\programming\Python\Mini projects\Task Manager app1.txt","r")
    print(f.read())

    f.close()

elif n == 3:
    new_task = {}
    f = open(r"C:\Users\aarya\OneDrive\Desktop\programming\Python\Mini projects\Task Manager app1.txt","r")
    print(f.read())
    f.seek(0) #whenevr yyou read the file, it goes to the EOF so bring it back to start.
    n = input("Enter task you want to delete: ")
    for line in f:
        k,v = line.split(" : ")
        if k != n:
            new_task[k] = v.strip()
    f.close()
    print(new_task)
    f = open(r"C:\Users\aarya\OneDrive\Desktop\programming\Python\Mini projects\Task Manager app1.txt","w")
    for k in new_task:
        f.write(k + " : "+ str(new_task[k])+"\n")

    f.close()

else:
    print("Invalid choice dumahh!")