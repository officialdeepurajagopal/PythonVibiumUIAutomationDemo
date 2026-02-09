import pytest
from vibium import browser


@pytest.fixture
async def vibe():
    v = await browser.launch(headless=False)
    yield v
    await v.quit()


pytest_plugins = ('pytest_asyncio',)
