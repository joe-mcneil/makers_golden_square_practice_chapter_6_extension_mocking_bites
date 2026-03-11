from o3_unit_testing_peer_classes.lib.secret_diary import *
from unittest.mock import Mock
import pytest

def test_secret_diary_start():
    diary = Mock()
    diary.read.return_value = "The rain in Spain is mainly on the plain."
    secret_diary = SecretDiary(diary)

    assert secret_diary.diary == diary

def test_secret_diary_starts_with_locked_diary():
    diary = Mock()
    diary.read.return_value = "The rain in Spain is mainly on the plain."
    secret_diary = SecretDiary(diary)
    with pytest.raises(Exception) as e:
        secret_diary.read()
    actual = str(e.value)

    assert actual == "Go away!"

def test_secret_diary_unlock_and_read_works():
    diary = Mock()
    diary.read.return_value = "The rain in Spain is mainly on the plain."
    secret_diary = SecretDiary(diary)
    secret_diary.unlock()

    assert secret_diary.read() == "The rain in Spain is mainly on the plain."

def test_secret_diary_unlocking_and_relocking():
    diary = Mock()
    diary.read.return_value = "The rain in Spain is mainly on the plain."
    secret_diary = SecretDiary(diary)
    secret_diary.unlock()
    secret_diary.lock()
    with pytest.raises(Exception) as e:
        secret_diary.read()
    actual = str(e.value)

    assert actual == "Go away!"