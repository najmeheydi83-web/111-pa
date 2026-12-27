from parking import *
def test_free_hours_111():
    assert parking_fee(0) == 0
    assert parking_fee(2) == 0
    assert parking_fee(3) == RATE
    assert parking_fee(4) == RATE *2
    assert parking_fee(6) == RATE *4
    assert parking_fee(7) == DAILY_CAP
    assert parking_fee(8) == DAILY_CAP


def test_valid_code_111():
    assert not is_valid_code ("afdftyfy")
    assert is_valid_code ("ahgfdsalk")
    assert is_valid_code ("ajihyuhuyoiuy")
    assert not is_valid_code ("poiuytrewqasdf")
    assert not is_valid_code ("")
    assert not is_valid_code ("abcd dcba")