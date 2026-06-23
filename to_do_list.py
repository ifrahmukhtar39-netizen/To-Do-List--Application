def show_progress(tasks):
    if len(tasks) == 0:
        return
    
    done_count = 0
    for t in tasks:
        if t["done"] == True:
            done_count += 1

    total_tasks = len(tasks)
    percentage = int((done_count/total_tasks) * 100)

    filled_length = int(20 * done_count/total_tasks)
    bar = '█' * filled_length + '░' * (20 - filled_length)

    print(f"\nProgress: [{bar}] {percentage}% {done_count/total_tasks} completed.")

def main():
    tasks = []

    while True:
        print("\n=== To-Do List ===")
        print("1. Add task")
        print("2. Show tasks")
        print("3. Mark Task as Done")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            print() # print empty line
            tasks_no = int(input("How many tasks you want to add? "))

            for i in range (tasks_no):
                task = input("Enter the task you want to add: ")
                tasks.append({
                               "task": task, 
                              "done": False
                          })
                print("Task added!")

        elif choice == '2':
            if len(tasks) == 0:
                print("To-Do list is empty. No task to view.")
            else:
                print("\nTasks: ")
                for index, task in enumerate(tasks):
                    status = "Done" if task["done"] else "Not Done"
                    print(f"{index + 1}. {task['task']} - {status}") 

                show_progress(tasks)

        elif choice == '3':
            task_index = int(input("Enter the task number to mark as done: ")) - 1
            if 0 <= task_index < len(tasks):
                tasks[task_index]["done"] = True
                print("Task marked as done!")
            else:
                print("Invalid task number.")

        elif choice == '4':
            print("Exiting the To-Do List.")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()


