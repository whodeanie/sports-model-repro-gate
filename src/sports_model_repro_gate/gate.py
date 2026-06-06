from dataclasses import dataclass
from typing import Iterable, List, Set, Tuple


REQUIRED_ARTIFACTS = {"data", "code", "seed"}


@dataclass(frozen=True)
class Claim:
    claim_id: str
    metric: str
    reported_value: float
    tolerance: float
    artifacts: Set[str]


@dataclass(frozen=True)
class ClaimReport:
    claim_id: str
    metric: str
    status: str
    delta: float
    reasons: List[str]


@dataclass(frozen=True)
class GateReport:
    decision: str
    pass_rate: float
    claims: List[ClaimReport]


def evaluate_claim(claim: Claim, reproduced_value: float) -> ClaimReport:
    reasons = []
    missing = sorted(REQUIRED_ARTIFACTS - claim.artifacts)
    if missing:
        reasons.append("missing_artifacts:" + ",".join(missing))
    delta = abs(claim.reported_value - reproduced_value)
    if delta > claim.tolerance:
        reasons.append("outside_tolerance")
    return ClaimReport(
        claim_id=claim.claim_id,
        metric=claim.metric,
        status="fail" if reasons else "pass",
        delta=round(delta, 6),
        reasons=reasons or ["reproduced_within_policy"],
    )


def release_gate(
    results: Iterable[Tuple[Claim, float]], required_pass_rate: float = 1.0
) -> GateReport:
    reports = [evaluate_claim(claim, value) for claim, value in results]
    passes = sum(report.status == "pass" for report in reports)
    pass_rate = passes / len(reports) if reports else 0.0
    return GateReport(
        decision="promote" if reports and pass_rate >= required_pass_rate else "block",
        pass_rate=round(pass_rate, 4),
        claims=reports,
    )
