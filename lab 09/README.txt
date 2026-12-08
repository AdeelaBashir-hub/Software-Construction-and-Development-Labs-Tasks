MVC TASK MANAGER - PYTHON

1. PROJECT FILES
- model.py: stores tasks and provides methods to add and retrieve them.
- view.py: displays the menu, accepts task descriptions, and displays tasks.
- controller.py: handles user choices and connects the Model with the View.
- main.py: creates the objects and starts the application.

2. HOW TO RUN
Keep all four Python files in the same folder.
Open a terminal in that folder and run:
    python main.py

3. HOW THE APPLICATION WORKS
The user selects an option in the View. The Controller reads the choice,
asks the View for a task when needed, and tells the Model to store it.
When tasks are requested, the Controller gets them from the Model and
passes them to the View for display.

4. ADVANTAGES OF MVC
- Separation of concerns: data, user interface, and application flow are separate.
- Modularity: each component can be developed separately.
- Testability: the Model, View, and Controller can be tested independently.
- Maintainability: changes in one component have less effect on others.
- Reusability and scalability: components can be reused and the application
  can be expanded more easily.

5. CHALLENGES FACED
- Dividing responsibilities correctly between the three components.
- Connecting the components through the Controller.
- Managing imports and keeping the four files in the same project folder.
- Handling empty input and invalid menu choices.

6. POTENTIAL IMPROVEMENTS
- Add options to mark tasks as completed, edit tasks, and delete tasks.
- Save tasks to a file or database so they remain after the program closes.
- Add task priorities and due dates.
- Add automated unit tests for each component.
- Build a graphical or web-based interface while keeping the MVC structure.

NOTE
This beginner version stores tasks in memory. Tasks are lost when the program
is closed. File or database storage can be added as a future improvement.
