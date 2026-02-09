import pytest
from workflows.login_workflow import login_flow


@pytest.mark.asyncio
async def test_login(vibe):
    await login_flow(vibe)