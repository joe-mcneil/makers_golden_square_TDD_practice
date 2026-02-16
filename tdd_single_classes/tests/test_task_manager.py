from tdd_single_classes.lib.task_manager import *
import pytest

def test_manager_add_task_returns_nothing():
    manager = TaskManager()
    actual = manager.add_task("Walk the dog")
    expected = None

    assert actual == expected

def test_manager_add_task_and_task_list_returns_task():
    manager = TaskManager()
    manager.add_task("Walk the dog")
    actual = manager.list_tasks()
    expected = "Walk the dog"

    assert actual == expected

def test_manager_add_two_tasks_and_task_list_returns_task():
    manager = TaskManager()
    manager.add_task("Walk the dog")
    manager.add_task("Do laundry")
    actual = manager.list_tasks()
    expected = "Walk the dog\nDo laundry"

    assert actual == expected

def test_manager_no_tasks_and_task_list_returns_empty_message():
    manager = TaskManager()
    actual = manager.list_tasks()
    expected = "There are no tasks to do."

    assert actual == expected

def test_manager_add_invalid_tasks_returns_an_error():
    manager = TaskManager()
    with pytest.raises(Exception) as e1:
        manager.add_task()
    with pytest.raises(Exception) as e2:
        manager.add_task(9)
    actual1 = str(e1.value)
    actual2 = str(e2.value)
    expected = "Please enter a string descriptor for your task."

    assert actual1 == expected
    assert actual2 == expected

def test_manager_mark_complete():
    manager = TaskManager()
    manager.add_task("Walk the dog")
    manager.add_task("Do laundry")
    manager.mark_complete("Walk the dog")
    actual = manager.list_tasks()
    expected = "Do laundry"

    assert expected == actual

def test_task_manager_mark_complete_invalid_inputs():
    manager = TaskManager()
    manager.add_task("Walk the dog")
    manager.add_task("Do laundry")
    with pytest.raises(Exception) as e1:
        manager.mark_complete("Hoover living room")
    with pytest.raises(Exception) as e2:
        manager.mark_complete()
    with pytest.raises(Exception) as e3:
        manager.mark_complete(9)
    actual1 = str(e1.value)
    actual2 = str(e2.value)
    actual3 = str(e3.value)
    expected = "No such task in list, please ensure you input a correctly spelled string."

    assert actual1 == expected
    assert actual2 == expected
    assert actual3 == expected


