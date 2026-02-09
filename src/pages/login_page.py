from pages.base_page import BasePage


class LoginPage(BasePage):

    async def open(self):
        await self.navigate("https://rahulshettyacademy.com/loginpagePractise/")

    async def login(self, username, password):
        await self.type("#username", username)
        await self.type("#password", password)
        await self.click("#signInBtn")

    async def check_login_success(self):
        element = await self.vibe.find(".nav-link.btn.btn-primary")
        assert element is not None, "Login failed: Success element not found"
