class TaskManager:
    # User-facing properties:
    #   task_list: list

    def __init__(self):
        # Parameters:
        #   None.
        # Side Effects:
        #   Creates an empty list for tasks to go in.
        self.task_list = []

    def add_task(self, task=None):
        # Parameters:
        #   task: string representing a single task
        # Returns:
        #   Nothing
        # Side Effects:
        #   Saves the task to the task list self object.
        #   If the input is not a string/nothing, throws an exception.
        if type(task) == str:
            self.task_list.append(task)
        else:
            raise Exception("Please enter a string descriptor for your task.")

    def list_tasks(self):
        # Returns:
        #   A nicely formatted n-string to-do list all the tasks to do.
        # Side Effects:
        #   Throws an exception if there are no tasks to list.
        if self.task_list != []:
            return "\n".join(self.task_list)
        else:
            return "There are no tasks to do."


    def mark_complete(self, task=None):
        # Parameters:
        #   task: string representing a single completed task
        # Returns:
        #   Nothing
        # Side Effects:
        # If the string is a task in the task list, removes it.
        # If it is not, tells the user it isn't in the list, or they've misspelled.
        # If inputted with nothing or a non-string, throws an exception.
        if type(task) == str and task in self.task_list:
            self.task_list.remove(task)
        else:
            raise Exception("No such task in list, please ensure you input a correctly spelled string.")

        pass # No code here yet

