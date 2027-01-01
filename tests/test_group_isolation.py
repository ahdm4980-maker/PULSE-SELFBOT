from app.groups.manager import GroupManager

def test_group_settings_are_isolated() -> None:
    manager = GroupManager()
    a = manager.get_settings('group-a')
    b = manager.get_settings('group-b')
    a.anti_spam_enabled = True
    assert b.anti_spam_enabled is False
