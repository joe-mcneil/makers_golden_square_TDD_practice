# Task Manager Class Design Recipe

## 1. Describe the Problem

_As a user
So that I can keep track of my tasks
I want a program that I can add todo tasks to and see a list of them.

As a user
So that I can focus on tasks to complete
I want to mark tasks as complete and have them disappear from the list._

## 2. Design the Class Interface

```python
# EXAMPLE

class TaskManager:
    # User-facing properties:
    #   task_list: list

    def __init__(self):
        # Parameters:
        #   None.
        # Side Effects:
        #   Creates an empty list for tasks to go in.
        pass # No code here yet

    def add_task(self, task):
        # Parameters:
        #   task: string representing a single task
        # Returns:
        #   Nothing
        # Side Effects:
        #   Saves the task to the task list self object.
        #   If the input is not a string/nothing, throws an exception.
        pass # No code here yet

    def task_list(self):
        # Returns:
        #   A nicely formatted n-string to-do list all the tasks to do.
        # Side Effects:
        #   Throws an exception if there are no tasks to list.
        pass # No code here yet

    def mark_complete(self):
        # Parameters:
        #   task: string representing a single completed task
        # Returns:
        #   Nothing
        # Side Effects:
        # If the string is a task in the task list, removes it.
        # If it is not, tells the user it isn't in the list, or they've misspelled.
        # If inputted with nothing or a non-string, throws an exception.
        pass # No code here yet
```

## 3. Create Examples as Tests

_Make a list of examples of how the class will behave in different situations._

``` python
# EXAMPLE

"""
Add task returns nothing
"""
manager = TaskManager()
manager.add_task("Walk the dog") # => None


"""
Add task and task_list returns the task
"""
manager = TaskManager()
manager.add_task("Walk the dog")
reminder.list_tasks() # => "Walk the dog"

"""
Add multiple tasks and task_list returns them
"""
manager = TaskManager()
manager.add_task("Walk the dog")
manager.add_task("Do laundry")
reminder.list_tasks() # => "Walk the dog
                            Do laundry"

"""
Add no task and task_list says there are none
"""
manager = TaskManager()
reminder.list_tasks() # => "There are no tasks to do."

"""
Add invalid task or no task and add_task raises an error
"""
manager = TaskManager()
reminder.add_task(9) # => raises an error
reminder.add_task() # => raises an error

"""
Add tasks, mark one complete, task_list no longer shows it
"""
manager = TaskManager()
manager.add_task("Walk the dog")  
manager.add_task("Do laundry")
manager.mark_complete("Walk the dog") 
reminder.task_list() # => "Do laundry"

"""
Add tasks, mark non-existent/invalid one complete, raise error
"""
manager = TaskManager()
manager.add_task("Walk the dog")  
manager.add_task("Do laundry")
manager.mark_complete("Hoover living room") # => raises error
reminder.mark_complete() # => "raises error
reminder.mark_complete(9) # => "raises error
```

## 4. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green, refactor to implement the behaviour._
