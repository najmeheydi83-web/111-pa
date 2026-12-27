from parking import *
def test_free_hours_111():
    assert parking_fee(1) == 0
    assert parking_fee(2) == 0
    assert parking_fee(3) == RATE
    assert parking_fee(6) == RATE *4
    assert parking_fee(7) == DAILY_CAP
    assert parking_fee(8) == DAILY_CAP
    assert parking_fee(10) == DAILY_CAP


def test_valid_code_111():
    assert not is_valid_code ("a" * 8)
    assert is_valid_code ("a" * 9)
    assert is_valid_code ("a" * 13)
    assert not is_valid_code ("a" * 14)
    assert not is_valid_code ("")
    assert not is_valid_code ("abcd dcba")