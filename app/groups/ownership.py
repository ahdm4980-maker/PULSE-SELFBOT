from dataclasses import dataclass

@dataclass(frozen=True)
class GroupOwnership:
    group_id: str
    owner_id: str
    approved: bool = False
