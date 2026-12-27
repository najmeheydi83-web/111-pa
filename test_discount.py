from parking import member_discount

def test_discount_111():
    assert member_discount(0) == 0
    assert member_discount(5) == 0
    assert member_discount(6) == 10
    assert member_discount(7) == 10