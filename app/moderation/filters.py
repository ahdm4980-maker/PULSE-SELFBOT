from dataclasses import dataclass

@dataclass(frozen=True)
class ModerationDecision:
    allowed: bool
    reason: str = 'not_evaluated'
