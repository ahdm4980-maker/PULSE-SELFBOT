from dataclasses import dataclass

@dataclass
class GroupSettings:
    group_id: str
    moderation_enabled: bool = False
    anti_spam_enabled: bool = False
    link_filter_enabled: bool = False

class GroupManager:
    def __init__(self) -> None:
        self._settings: dict[str, GroupSettings] = {}

    def get_settings(self, group_id: str) -> GroupSettings:
        if group_id not in self._settings:
            self._settings[group_id] = GroupSettings(group_id=group_id)
        return self._settings[group_id]
