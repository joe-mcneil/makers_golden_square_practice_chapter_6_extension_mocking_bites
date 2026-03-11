from o1_unit_testing_parent_child_classes.lib.task_list import TaskList
from unittest.mock import Mock

def test_task_list_initially_empty():
    task_list = TaskList()
    assert task_list.tasks == []


def test_tasks_initially_not_all_complete():
    task_list = TaskList()
    assert task_list.all_complete() == False

# Unit test `#tests` and `#all_complete` behaviour

def test_tasks_adding_tasks():
    task_list = TaskList()
    mock_task_1 = Mock()
    mock_task_2 = Mock()
    task_list.add(mock_task_1)
    task_list.add(mock_task_2)

    assert task_list.tasks == [mock_task_1, mock_task_2]

def test_tasks_adding_tasks_then_all_method_returns_them():
    task_list = TaskList()
    mock_task_1 = Mock()
    mock_task_2 = Mock()
    task_list.add(mock_task_1)
    task_list.add(mock_task_2)

    assert task_list.all() == [mock_task_1, mock_task_2]

def test_tasks_adding_tasks_then_all_complete_returns_False():
    task_list = TaskList()
    mock_task_1 = Mock()
    mock_task_2 = Mock()
    mock_task_1.is_complete.return_value = False
    mock_task_2.is_complete.return_value = True
    task_list.add(mock_task_1)
    task_list.add(mock_task_2)
    assert task_list.all_complete() == False

