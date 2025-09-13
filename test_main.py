import unittest
from unittest.mock import patch, MagicMock
from main import Todo, TodoList, TodoUI

class TestTodo(unittest.TestCase):

    def test_todo_creation(self):
        todo = Todo("Buy groceries")
        self.assertEqual(todo.title, "Buy groceries")
        self.assertFalse(todo.completion_status)

    def test_todo_creation_with_status(self):
        todo = Todo("Pay bills", True)
        self.assertEqual(todo.title, "Pay bills")
        self.assertTrue(todo.completion_status)

    def test_toggle_status(self):
        todo = Todo("Walk the dog")
        todo.toggleStatus()
        self.assertTrue(todo.completion_status)
        todo.toggleStatus()
        self.assertFalse(todo.completion_status)

    def test_get_title(self):
        todo = Todo("Clean the house")
        self.assertEqual(todo.getTitle(), "Clean the house")

    def test_get_status(self):
        todo = Todo("Do laundry", True)
        self.assertTrue(todo.getStatus())
        todo = Todo("Read a book", False)
        self.assertFalse(todo.getStatus())

    def test_to_string_with_status(self):
        todo = Todo("Learn Python", True)
        self.assertEqual(todo.toString(1, True), "1. [\u2713] Learn Python")
        todo = Todo("Write tests", False)
        self.assertEqual(todo.toString(2, True), "2. [ ] Write tests")

    def test_to_string_without_status(self):
        todo = Todo("Deploy app", True)
        self.assertEqual(todo.toString(3, False), "3. Deploy app")
        todo = Todo("Monitor server", False)
        self.assertEqual(todo.toString(4, False), "4. Monitor server")

class TestTodoList(unittest.TestCase):

    def setUp(self):
        self.todo_list = TodoList(items=[])

    def test_add_item(self):
        self.assertTrue(self.todo_list.addItem("Take out trash"))
        self.assertEqual(len(self.todo_list.items), 1)
        self.assertEqual(self.todo_list.items[0].title, "Take out trash")
        self.assertFalse(self.todo_list.items[0].completion_status)

    def test_remove_item(self):
        self.todo_list.addItem("Grocery shopping")
        self.assertTrue(self.todo_list.removeItem(0))
        self.assertTrue(self.todo_list.isListEmpty())
        self.assertFalse(self.todo_list.removeItem(0)) # Removing from an empty list

    def test_remove_item_invalid_index(self):
        self.todo_list.addItem("Walk the cat")
        self.assertFalse(self.todo_list.removeItem(1))
        self.assertFalse(self.todo_list.removeItem(-1))
        self.assertEqual(self.todo_list.getItemCount(), 1)

    def test_toggle_item_status(self):
        self.todo_list.addItem("Mow the lawn")
        self.assertTrue(self.todo_list.toggleItemStatus(0))
        self.assertTrue(self.todo_list.items[0].completion_status)
        self.assertTrue(self.todo_list.toggleItemStatus(0))
        self.assertFalse(self.todo_list.items[0].completion_status)

    def test_toggle_item_status_invalid_index(self):
        self.todo_list.addItem("Wash the car")
        self.assertFalse(self.todo_list.toggleItemStatus(1))
        self.assertFalse(self.todo_list.toggleItemStatus(-1))
        self.assertFalse(self.todo_list.items[0].completion_status)

    def test_get_all_items(self):
        self.todo_list.addItem("Feed the fish")
        self.todo_list.addItem("Water plants")
        items = self.todo_list.getAllItems()
        self.assertEqual(len(items), 2)
        self.assertEqual(items[0].title, "Feed the fish")
        self.assertEqual(items[1].title, "Water plants")

    def test_is_list_empty(self):
        self.assertTrue(self.todo_list.isListEmpty())
        self.todo_list.addItem("Do yoga")
        self.assertFalse(self.todo_list.isListEmpty())

    def test_get_item_count(self):
        self.assertEqual(self.todo_list.getItemCount(), 0)
        self.todo_list.addItem("Meditate")
        self.assertEqual(self.todo_list.getItemCount(), 1)
        self.todo_list.addItem("Reflect")
        self.assertEqual(self.todo_list.getItemCount(), 2)

class TestTodoUI(unittest.TestCase):

    def setUp(self):
        self.todo_list = TodoList(items=[])
        self.todo_ui = TodoUI(self.todo_list)

    @patch('builtins.input', return_value="Test Task")
    @patch('builtins.print')
    def test_handle_create_task(self, mock_print, mock_input):
        self.todo_ui.handleCreateTask()
        self.assertEqual(self.todo_list.getItemCount(), 1)
        self.assertEqual(self.todo_list.getAllItems()[0].title, "Test Task")
        mock_print.assert_called_with("\n[INFO] Task 'Test Task' created successfully!")

    @patch('builtins.input', return_value="")
    @patch('builtins.print')
    def test_handle_create_task_empty_title(self, mock_print, mock_input):
        self.todo_ui.handleCreateTask()
        self.assertEqual(self.todo_list.getItemCount(), 0)
        mock_print.assert_called_with("\n[INFO] Failed to create task. Title cannot be empty.")

    @patch('builtins.input', return_value="1")
    @patch('builtins.print')
    def test_handle_toggle_task(self, mock_print, mock_input):
        self.todo_list.addItem("Task to toggle")
        self.todo_ui.handleToggleTask()
        self.assertTrue(self.todo_list.getAllItems()[0].completion_status)
        mock_print.assert_called_with("\n[INFO] Task status toggled successfully!")

    @patch('builtins.input', return_value="1")
    @patch('builtins.print')
    def test_handle_toggle_task_invalid_index(self, mock_print, mock_input):
          self.todo_ui.todo_list.items = []
          self.todo_ui.handleToggleTask()
          mock_print.assert_called_with("\n[INFO] No tasks found. Your todo list is empty!")
          self.todo_list.addItem("Task to toggle")
          self.todo_ui.todo_list.items[0].completion_status = False
          self.todo_ui.handleToggleTask()
          mock_print.assert_called_with("\n[INFO] Task status toggled successfully!")
    @patch('builtins.input', return_value="invalid")
    @patch('builtins.print')
    def test_handle_toggle_task_invalid_input(self, mock_print, mock_input):
        self.todo_list.addItem("Task to toggle")
        self.todo_ui.handleToggleTask()
        mock_print.assert_called_with("\n[INFO] Invalid input. Please enter a number.")

    @patch('builtins.input', return_value="1")
    @patch('builtins.print')
    def test_handle_remove_task(self, mock_print, mock_input):
        self.todo_list.addItem("Task to remove")
        self.todo_ui.handleRemoveTask()
        self.assertTrue(self.todo_list.isListEmpty())
        mock_print.assert_called_with("\n[INFO] Task removed successfully!")

    @patch('builtins.input', return_value="invalid")
    @patch('builtins.print')
    def test_handle_remove_task_invalid_input(self, mock_print, mock_input):
        self.todo_list.addItem("Task to remove")
        self.todo_ui.handleRemoveTask()
        mock_print.assert_called_with("\n[INFO] Invalid input. Please enter a number.")
    @patch('builtins.input', return_value="1")
    @patch('builtins.print')
    def test_handle_remove_task_empty_list(self, mock_print, mock_input):
        self.todo_ui.todo_list.items = []
        self.todo_ui.handleRemoveTask()
        mock_print.assert_called_with("\n[INFO] No tasks found. Your todo list is empty!")

    @patch('builtins.print')
    def test_display_tasks_empty(self, mock_print):
        self.todo_ui.displayTasks([])
        mock_print.assert_called_with("\n[INFO] No tasks found. Your todo list is empty!")

    @patch('builtins.print')
    def test_display_tasks_non_empty(self, mock_print):
        self.todo_list.addItem("Task 1")
        self.todo_list.addItem("Task 2")
        self.todo_ui.displayTasks(self.todo_list.getAllItems())
        # Check if the displayTasks method printed the tasks.  A more robust check could examine the exact output,
        # but this verifies that the loop is running and attempting to print something.  Assumes toString method works correctly.
        self.assertTrue(mock_print.call_count > 0)

    @patch('builtins.print')
    def test_display_message(self, mock_print):
        self.todo_ui.displayMessage("Test message")
        mock_print.assert_called_with("\n[INFO] Test message")

    @patch('builtins.input', return_value='5')
    @patch('builtins.print')
    def test_run_application_exit(self, mock_print, mock_input):
        with self.assertRaises(SystemExit) as context:
             with patch.object(self.todo_ui, 'getUserInput', side_effect=['5']):
               self.todo_ui.runApplication()

        # Verify the exit message
        mock_print.assert_called_with("\n[INFO] Exiting application. Goodbye!")