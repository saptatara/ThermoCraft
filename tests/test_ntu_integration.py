from backend.calculations.ntu import effectiveness_ntu

def test_ntu_counterflow():
    eff = effectiveness_ntu(0.5, 2.0)
    assert 0 < eff <= 1, "NTU effectiveness must be between 0 and 1."
    print(f"NTU test passed with effectiveness: {eff:.4f}")

if __name__ == "__main__":
    test_ntu_counterflow()

