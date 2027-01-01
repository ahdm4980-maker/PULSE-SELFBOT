import pytest
from app.account.client import AccountClient

@pytest.mark.asyncio
async def test_account_transport_is_not_enabled() -> None:
    with pytest.raises(NotImplementedError):
        await AccountClient().connect()
