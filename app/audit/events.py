from dataclasses import dataclass, field
from datetime import datetime, timezone

@dataclass(frozen=True)
class AuditEvent:
    group_id: str
    actor_id: str
    action: str
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
