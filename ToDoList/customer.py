from task import Task


class Customer:
    def __init__(self, cid, cname, username, password):
        self.cid = cid
        self.cname = cname
        self.username = username
        self.password = password
        self.tasks = []

    def get_cid(self):
        return self.cid

    def get_cname(self):
        return self.cname

    def get_username(self):
        return self.username

    def get_password(self):
        return self.password

    def set_cid(self, cid):
        self.cid = cid

    def set_cname(self, cname):
        self.cname = cname

    def set_username(self, username):
        self.username = username

    def set_password(self, password):
        self.password = password

    def authenticate(self, username, password):
        return (
            self.username == username
            and self.password == password
        )

    def get_taskById(self, task_id):
        for current_task in self.tasks:
            if current_task.get_task_id() == task_id:
                return current_task

        return None

    def add_task(self, new_task):
        self.tasks.append(new_task)
        print("Task added successfully.")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks found.")
            return

        print("\nYOUR TASKS")

        for current_task in self.tasks:
            print("Task ID:", current_task.get_task_id())
            print("Task Name:", current_task.get_task_name())
            print(
                "Task Description:",
                current_task.get_task_description()
            )
            print(
                "Task Status:",
                current_task.get_task_status()
            )
            print("-------------------------")

    def delete_task(self, task_id):
        current_task = self.get_taskById(task_id)

        if current_task:
            self.tasks.remove(current_task)
            return True

        return False

    def modify_task(
        self,
        task_id,
        new_name,
        new_description,
        new_status
    ):
        current_task = self.get_taskById(task_id)

        if current_task:
            current_task.set_task_name(new_name)
            current_task.set_task_description(
                new_description
            )
            current_task.set_task_status(new_status)
            return True

        return False

    def customer_choices(self):
        print("\nCUSTOMER MENU")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. View Tasks")
        print("4. Modify Task")
        print("5. Exit Customer Panel")

        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid number.")
            return True

        match choice:
            case 1:
                task_id = input("Enter task ID: ")

                if self.get_taskById(task_id):
                    print("Task ID already exists.")
                    return True

                task_name = input("Enter task name: ")
                description = input(
                    "Enter task description: "
                )
                status = input("Enter task status: ")

                new_task = Task(
                    task_id,
                    task_name,
                    description,
                    status,
                    self.username
                )

                self.add_task(new_task)

            case 2:
                task_id = input(
                    "Enter task ID to delete: "
                )

                if self.delete_task(task_id):
                    print("Task deleted successfully.")
                else:
                    print("Task not found.")

            case 3:
                self.view_tasks()

            case 4:
                task_id = input(
                    "Enter task ID to modify: "
                )

                if not self.get_taskById(task_id):
                    print("Task not found.")
                    return True

                new_name = input(
                    "Enter new task name: "
                )
                new_description = input(
                    "Enter new task description: "
                )
                new_status = input(
                    "Enter new task status: "
                )

                self.modify_task(
                    task_id,
                    new_name,
                    new_description,
                    new_status
                )

                print("Task modified successfully.")

            case 5:
                print("Exiting customer panel.")
                return False

            case _:
                print("Invalid choice.")

        return True