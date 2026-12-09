from playwright.sync_api import Page

class SearchByAuthorPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.search_input = "input[placeholder*='оиск']"

    def search_for(self, author: str) -> None:
        """Поиск по автору (по сути, тот же поиск, но другой запрос)."""
        self.page.goto("https://www.chitai-gorod.ru")
        self.page.fill(self.search_input, author)
        self.page.press(self.search_input, "Enter")
        self.page.wait_for_load_state("networkidle")
