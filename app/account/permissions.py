from dataclasses import dataclass

@dataclass(frozen=True)
class AccountPermissions:
    can_read_messages: bool = False
    can_delete_messages: bool = False
    can_restrict_members: bool = False
    can_manage_admins: bool = False
