class TaskController:
    """Connects the Model and View and controls application flow."""

    def __init__(self, model, view):
        self.model = model
        self.view = view

    def add_task(self):
        task = self.view.get_task_input()

        if task:
            self.model.add_task(task)
            self.view.show_message("Task added successfully.")
        else:
            self.view.show_message("Task cannot be empty.")

    def show_tasks(self):
        tasks = self.model.get_tasks()
        self.view.display_tasks(tasks)

    def run(self):
        while True:
            self.view.show_menu()
            choice = input("Choose an option (1-3): ").strip()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.show_tasks()
            elif choice == "3":
                self.view.show_message("Thank you for using Task Manager.")
                break
            else:
                self.view.show_message("Invalid choice. Please enter 1, 2, or 3.")
