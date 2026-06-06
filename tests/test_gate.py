from sports_model_repro_gate import Claim, evaluate_claim, release_gate


def test_passes_reproduced_claim_with_required_artifacts():
    claim = Claim("c1", "brier_score", 0.218, 0.01, {"data", "code", "seed"})
    result = evaluate_claim(claim, reproduced_value=0.222)
    assert result.status == "pass"


def test_fails_claim_outside_tolerance():
    claim = Claim("c1", "accuracy", 0.71, 0.02, {"data", "code", "seed"})
    result = evaluate_claim(claim, reproduced_value=0.65)
    assert result.status == "fail"
    assert "outside_tolerance" in result.reasons


def test_gate_blocks_missing_artifacts():
    claim = Claim("c1", "accuracy", 0.71, 0.02, {"code"})
    report = release_gate([(claim, 0.71)])
    assert report.decision == "block"
    assert report.pass_rate == 0.0


def test_gate_requires_all_claims_to_pass_by_default():
    good = Claim("good", "brier_score", 0.21, 0.01, {"data", "code", "seed"})
    bad = Claim("bad", "accuracy", 0.80, 0.01, {"data", "code", "seed"})
    report = release_gate([(good, 0.215), (bad, 0.70)])
    assert report.decision == "block"
