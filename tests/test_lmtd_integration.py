from backend.calculations.lmtd import lmtd

def test_lmtd_basic():
    result = lmtd(100, 80, 40, 60)
    expected = 40.0
    assert abs(result - expected) < 0.1, f"LMTD test failed: {result} != {expected}"

if __name__ == "__main__":
    test_lmtd_basic()
    print("LMTD basic test passed.")

