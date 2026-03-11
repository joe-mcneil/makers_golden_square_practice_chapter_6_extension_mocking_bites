from o3_unit_testing_peer_classes.lib.diary import *


def test_diary_start():
    diary = Diary("Hello world.")

    assert isinstance(diary, Diary) == True

def test_diary_read():
    diary = Diary("Had a good day at the beach today. Also I harbour secret nefarious plans"
                  " to commit crimes, which I would hate for other people to read about! "
                  "Good thing my diary is locked!")

    assert diary.read() == ("Had a good day at the beach today. Also I harbour secret nefarious plans"
                            " to commit crimes, which I would hate for other people to read about! "
                            "Good thing my diary is locked!")