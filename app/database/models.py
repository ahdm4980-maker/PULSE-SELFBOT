from dataclasses import dataclass

@dataclass(frozen=True)
class GroupRecord:
    group_id: str
    owner_id: str
    approved: bool = False
