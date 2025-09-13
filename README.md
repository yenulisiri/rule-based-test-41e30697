# Rule-Based Python Project

Pure rule-based Python project with comprehensive testing.

## Description
Rule-based testing: [
  {
    "functional_requirements": [
      "System shall prompt user for task title",
      "System shall validate that title is non-empty",
      "System shall create new Todo object with provided title",
      "System shall add the new task to the todo list",
      "System shall confirm successful task creation",
      "System shall display all todo items in indexed list format",
      "System shall show completion status using visual indicators (\u2713 for done, space for pending)",
      "System shall display message when no items exist",
      "System shall show items in the format: \"index. [status] title\"",
      "System shall display current task list before allowing selection",
      "System shall prompt user for task index to toggle",
      "System shall validate the provided index",
      "System shall toggle the completion status of the selected task",
      "System shall provide feedback on successful toggle operation",
      "System shall handle invalid index inputs gracefully",
      "System shall display current task list before allowing selection",
      "System shall prompt user for task index to remove",
      "System shall validate the provided index",
      "System shall remove the selected task from the list",
      "System shall provide feedback on successful removal",
      "System shall handle invalid index inputs with appropriate error messages",
      "System shall display main menu with all available options",
      "System shall accept user choice input (1-5)",
      "System shall execute corresponding functionality based on user choice",
      "System shall handle invalid menu selections",
      "System shall provide exit option to terminate application",
      "System shall handle keyboard interrupts gracefully"
    ],
    "non_functional_requirements": [
      "Command-line interface with text-based menu system",
      "Clear prompts for user input",
      "Consistent formatting for task display",
      "Visual status indicators for task completion",
      "Error messages for invalid inputs",
      "Standard keyboard for input",
      "Display terminal or console window",
      "Python 3.x runtime environment",
      "Standard Python input/output libraries",
      "Application startup time shall not exceed 2 seconds",
      "Response time for user actions shall not exceed 1 second",
      "System shall handle up to 1000 todo items efficiently",
      "System shall handle invalid user inputs without crashing",
      "System shall provide graceful error handling for all exceptions",
      "System shall maintain data integrity during runtime",
      "Menu options shall be clearly labeled and numbered",
      "Error messages shall be informative and user-friendly",
      "User shall be able to learn basic operations within 5 minutes",
      "Code shall follow object-oriented design principles",
      "Classes shall have clear separation of concerns",
      "Code shall include appropriate error handling"
    ],
    "constraints": [
      "Console-based interface only",
      "No persistent storage (data lost when application closes)",
      "Single-user application",
      "Python runtime environment required"
    ],
    "uml_entities": [
      {
        "name": "Todo",
        "attributes": [
          "title: string",
          "completion_status: boolean"
        ],
        "methods": [
          "toggleStatus()",
          "getTitle()",
          "getStatus()",
          "toString()"
        ]
      },
      {
        "name": "TodoList",
        "attributes": [
          "items: list<Todo>"
        ],
        "methods": [
          "addItem(title: string)",
          "removeItem(index: int)",
          "toggleItemStatus(index: int)",
          "getAllItems()",
          "isListEmpty()",
          "getItemCount()"
        ]
      },
      {
        "name": "TodoUI",
        "attributes": [
          "todo_list: TodoList"
        ],
        "methods": [
          "displayMenu()",
          "getUserInput()",
          "displayTasks(tasks: list<Todo>)",
          "displayMessage(message: string)",
          "handleCreateTask()",
          "handleToggleTask()",
          "handleRemoveTask()",
          "runApplication()"
        ]
      }
    ],
    "relationships": [
      {
        "from": "TodoList",
        "to": "Todo",
        "type": "composition",
        "label": "contains"
      },
      {
        "from": "TodoUI",
        "to": "TodoList",
        "type": "association",
        "label": "manages"
      }
    ],
    "sequence_diagram": {
      "participants": [
        {
          "name": "User",
          "type": "actor"
        },
        {
          "name": "TodoApplication",
          "type": "boundary"
        },
        {
          "name": "TodoUI",
          "type": "control"
        },
        {
          "name": "TodoList",
          "type": "entity"
        },
        {
          "name": "Todo",
          "type": "entity"
        }
      ],
      "messages": [
        {
          "order": 1,
          "from": "User",
          "to": "TodoApplication",
          "message": "start()"
        },
        {
          "order": 2,
          "from": "TodoApplication",
          "to": "TodoUI",
          "message": "displayMainMenu()"
        },
        {
          "order": 3,
          "from": "TodoUI",
          "to": "User",
          "message": "show main menu options"
        },
        {
          "order": 4,
          "from": "User",
          "to": "TodoUI",
          "message": "selectOption(\"1: Create Task\")"
        },
        {
          "order": 5,
          "from": "TodoUI",
          "to": "User",
          "message": "promptForTitle()"
        },
        {
          "order": 6,
          "from": "User",
          "to": "TodoUI",
          "message": "provideTitle(\"Buy groceries\")"
        },
        {
          "order": 7,
          "from": "TodoUI",
          "to": "TodoList",
          "message": "createAndAddTask(\"Buy groceries\")"
        },
        {
          "order": 8,
          "from": "TodoList",
          "to": "Todo",
          "message": "new Todo(\"Buy groceries\")"
        },
        {
          "order": 9,
          "from": "Todo",
          "to": "TodoList",
          "message": "return new Todo object"
        },
        {
          "order": 10,
          "from": "TodoList",
          "to": "TodoList",
          "message": "add Todo object to list"
        },
        {
          "order": 11,
          "from": "TodoList",
          "to": "TodoUI",
          "message": "confirmTaskCreation()"
        },
        {
          "order": 12,
          "from": "TodoUI",
          "to": "User",
          "message": "displayMessage(\"Task 'Buy groceries' created.\")"
        },
        {
          "order": 13,
          "from": "TodoUI",
          "to": "TodoApplication",
          "message": "return to main menu"
        }
      ]
    },
    "use_case_diagram": {
      "actors": [
        {
          "name": "User",
          "alias": "A_USER"
        }
      ],
      "system_boundary": {
        "name": "Todo Application",
        "use_cases": [
          {
            "name": "Task Creation",
            "alias": "UC_CREATE"
          },
          {
            "name": "Task Viewing",
            "alias": "UC_VIEW"
          },
          {
            "name": "Task Toggle",
            "alias": "UC_TOGGLE"
          },
          {
            "name": "Task Removal",
            "alias": "UC_REMOVE"
          },
          {
            "name": "Menu Navigation",
            "alias": "UC_NAVIGATE"
          }
        ]
      },
      "associations": [
        {
          "from": "A_USER",
          "to": "UC_CREATE"
        },
        {
          "from": "A_USER",
          "to": "UC_VIEW"
        },
        {
          "from": "A_USER",
          "to": "UC_TOGGLE"
        },
        {
          "from": "A_USER",
          "to": "UC_REMOVE"
        },
        {
          "from": "A_USER",
          "to": "UC_NAVIGATE"
        }
      ]
    }
  }
]

## Files
- `main.py`: Main rule-based Python code (your original code)
- `test_main.py`: Unit tests for the rule-based code
- `.github/workflows/python-tests.yml`: GitHub Actions workflow for testing

## Project Structure
This repository contains:
1. Your original rule-based code in `main.py`
2. Unit tests specifically designed to test your rule-based code
3. Automated testing via GitHub Actions

## Running Tests Locally

```bash
# Run unit tests
python -m unittest test_main.py -v

# Run with coverage (if coverage installed)
python -m coverage run -m unittest test_main.py
python -m coverage report
```

## Test Status

![Python Tests](https://github.com/yenulisiri/rule-based-test-41e30697/actions/workflows/python-tests.yml/badge.svg)

View test results: https://github.com/yenulisiri/rule-based-test-41e30697/actions

## What This Tests
This project tests your rule-based code against the specified test cases to validate:
- Correctness of business logic
- Proper error handling
- Expected functionality
- Edge cases and boundary conditions
