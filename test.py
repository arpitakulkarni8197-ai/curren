from currency import inr_to_usd, usd_to_inr

def test_inr():
    assert inr_to_usd(980) == 10

def test_usd():
    assert usd_to_inr(10) == 980