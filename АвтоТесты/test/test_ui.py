from playwright.sync_api import Page
from page.search_page import SearchPage

def test_search_by_title_ui(page: Page) -> None:
    """Позитивный UI-тест: поиск по названию."""
    page.goto("https://www.chitai-gorod.ru")
    search = SearchPage(page)
    search.search_for("Евгений Онегин")
    assert "Евгений Онегин" in page.title()
