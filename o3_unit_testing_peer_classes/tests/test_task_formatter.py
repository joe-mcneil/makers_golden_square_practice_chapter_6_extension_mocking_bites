from unittest.mock import Mock
from o3_unit_testing_peer_classes.lib.task_formatter import *

def test_task_formatter_start():
    task = Mock()
    task.title = "Wash Cat"
    task.complete = False
    formatter = TaskFormatter(task)
    pass

def test_task_formatter_format_incomplete_task():
    task = Mock()
    task.title = "Wash Cat"
    task.complete = False
    formatter = TaskFormatter(task)

    assert formatter.format() == "- [ ] Wash Cat"

def test_task_formatter_format_complete_task():
    task = Mock()
    task.title = "Wash Cat"
    task.complete = True
    formatter = TaskFormatter(task)

    assert formatter.format() == "- [X] Wash Cat"
