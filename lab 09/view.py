class TaskView:
    """Displays information and gets input from the user."""

    def show_menu(self):
        print("\n===== TASK MANAGER =====")
        print("1. Add task")
        print("2. View tasks")
        print("3. Exit")

    def get_task_input(self):
        return input("Enter task description: ").strip()

    def display_tasks(self, tasks):
        print("\n----- YOUR TASKS -----")
        if not tasks:
            print("No tasks available.")
        else:
            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task}")

    def show_message(self, message):
        print(message)
