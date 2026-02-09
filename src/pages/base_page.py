class BasePage:

    def __init__(self, vibe):
        self.vibe = vibe

    async def navigate(self, url):
        return await self.vibe.go(url)

    async def find(self, selector):
        return await self.vibe.find(selector)

    async def click(self, selector):
        el = await self.vibe.find(selector)
        await el.click()

    async def type(self, selector, text):
        el = await self.vibe.find(selector)
        await el.type(text)

    async def check_element_visible(self, selector):
        return await self.vibe.find(selector)
