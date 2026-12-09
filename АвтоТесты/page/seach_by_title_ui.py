from playwright.sync_api import Page

class SearchByTitlePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.search_input = "input[placeholder*='оиск']"

    def search_for(self, text: str) -> None:
        """Ввод текста в поисковую строку."""
        self.page.goto("https://www.chitai-gorod.ru")
        self.page.fill(self.search_input, text)
        self.page.press(self.search_input, "Enter")
        self.page.wait_for_load_state("networkidle")