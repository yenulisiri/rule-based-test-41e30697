class Todo:
    def __init__(self, title: str="", completion_status: bool=False):
        self.title = title
        self.completion_status = completion_status
    def Todo(self, title: str):
        pass
    def toggleStatus(self) -> None:
            self.completion_status = not self.completion_status
    def getTitle(self) -> str:
            return self.title
    def getStatus(self) -> bool:
            return self.completion_status
    def toString(self, index: int, include_status: bool) -> str:
            status_indicator = '\u2713' if self.completion_status else ' '
            if include_status:
                return f"{index}. [{status_indicator}] {self.title}"
            else:
                return f"{index}. {self.title}"

class TodoList:
    def __init__(self, items: list[Todo]=None, todo : contains=None):
        self.items = items
        self.todo : contains = todo : contains
    def TodoList(self):
        pass
    def addItem(self, title: str) -> bool:
            try:
                new_todo = Todo(title)
                self.items.append(new_todo)
                return True
            except ValueError:
                return False
    def removeItem(self, index: int) -> bool:
            if 0 <= index < len(self.items):
                del self.items[index]
                return True
            return False
    def toggleItemStatus(self, index: int) -> bool:
            if 0 <= index < len(self.items):
                self.items[index].toggleStatus()
                return True
            return False
    def getAllItems(self) -> list[Todo]:
            return self.items
    def isListEmpty(self) -> bool:
            return len(self.items) == 0
    def getItemCount(self) -> int:
            return len(self.items)

class TodoUI:
    def __init__(self, todo_list: TodoList=None):
        self.todo_list = todo_list
    def TodoUI(self):
        pass
    def displayMenu(self) -> None:
            print("\n--- Todo Application Menu ---")
            print("1. Create New Task")
            print("2. View All Tasks")
            print("3. Toggle Task Status")
            print("4. Remove Task")
            print("5. Exit")
            print("----------------------------")
    def getUserInput(self, prompt: str) -> str:
            return input(prompt).strip()
    def displayTasks(self, tasks: list[Todo]) -> None:
            if not tasks:
                self.displayMessage("No tasks found. Your todo list is empty!")
                return
            self.displayMessage("\n--- Your Todo List ---")
            for i, task in enumerate(tasks):
                print(task.toString(i + 1))
            self.displayMessage("----------------------")
    def displayMessage(self, message: str) -> None:
            print(f"\n[INFO] {message}")
    def handleCreateTask(self) -> None:
            title = self.getUserInput("Enter task title: ")
            if self.todo_list.addItem(title):
                self.displayMessage(f"Task '{title}' created successfully!")
            else:
                self.displayMessage("Failed to create task. Title cannot be empty.")
    def handleToggleTask(self) -> None:
            self.displayTasks(self.todo_list.getAllItems())
            if self.todo_list.isListEmpty():
                return
            try:
                index_str = self.getUserInput("Enter the number of the task to toggle: ")
                index = int(index_str) - 1 # Adjust for 0-based indexing
                if self.todo_list.toggleItemStatus(index):
                    self.displayMessage("Task status toggled successfully!")
                else:
                    self.displayMessage("Invalid task number. Please try again.")
            except ValueError:
                self.displayMessage("Invalid input. Please enter a number.")
    def handleRemoveTask(self) -> None:
            self.displayTasks(self.todo_list.getAllItems())
            if self.todo_list.isListEmpty():
                return
            try:
                index_str = self.getUserInput("Enter the number of the task to remove: ")
                index = int(index_str) - 1 # Adjust for 0-based indexing
                if self.todo_list.removeItem(index):
                    self.displayMessage("Task removed successfully!")
                else:
                    self.displayMessage("Invalid task number. Please try again.")
            except ValueError:
                self.displayMessage("Invalid input. Please enter a number.")
    def runApplication(self) -> None:
            while True:
                try:
                    self.displayMenu()
                    choice = self.getUserInput("Enter your choice: ")
                    if choice == '1':
                        self.handleCreateTask()
                    elif choice == '2':
                        self.displayTasks(self.todo_list.getAllItems())
                    elif choice == '3':
                        self.handleToggleTask()
                    elif choice == '4':
                        self.handleRemoveTask()
                    elif choice == '5':
                        self.displayMessage("Exiting application. Goodbye!")
                        break
                    else:
                        self.displayMessage("Invalid choice. Please enter a number between 1 and 5.")
                except KeyboardInterrupt:
                    self.displayMessage("Application interrupted by user. Exiting.")
                    break

if __name__ == "__main__":
    todo_list = TodoList()
    try:
        todo_ui = TodoUI(todo_list)
    except TypeError:
        todo_ui = TodoUI()
    if hasattr(todo_ui, 'todo_list') and getattr(todo_ui, 'todo_list', None) is None:
        setattr(todo_ui, 'todo_list', todo_list)
    if hasattr(todo_ui, 'start') and callable(getattr(todo_ui, 'start')):
        todo_ui.start()

