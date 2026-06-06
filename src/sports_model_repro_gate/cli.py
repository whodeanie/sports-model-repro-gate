from .gate import Claim, release_gate


def main() -> int:
    claim = Claim("demo-1", "brier_score", 0.218, 0.01, {"data", "code", "seed"})
    print(release_gate([(claim, 0.222)]))
    return 0
