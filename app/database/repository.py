class GroupRepository:
    async def get_group(self, group_id: str):
        raise NotImplementedError

    async def save_group(self, record: object) -> None:
        raise NotImplementedError
