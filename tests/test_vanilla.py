# Test call / Put

from qfm.instruments.vanilla import Call, Put

def test_call_payoff():
    call = Call(strike = 100)
    assert call(120) == 20
    assert call(80) == 0
    assert call(101) == 1
    assert call(100) == 0

def test_put_payoff():
    put = Put(strike = 100)
    assert put(80) == 20
    assert put(120) == 0
    assert put(99) == 1
    assert put(100) == 0
    