from playwright.sync_api import Page


class BasePage:

    def __init__(self, page: Page, base_url: str=None):
        self.page = page
        self.base_url = base_url

    def navigate(self, url: str=None):
        if url:
            self.page.goto(url)
        elif self.base_url:
            self.page.goto(self.base_url)
        else:
            raise Exception(f"No url provided")

    def get_title(self) -> str:
        return self.page.title()

