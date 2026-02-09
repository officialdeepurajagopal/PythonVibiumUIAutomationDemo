from config.dev_env import USERNAME, PASSWORD, LOGIN_URL
from pages.login_page import LoginPage


async def login_flow(vibe):
    page = LoginPage(vibe)

    await page.navigate(LOGIN_URL)
    await page.login(USERNAME, PASSWORD)

    await page.check_login_success()
