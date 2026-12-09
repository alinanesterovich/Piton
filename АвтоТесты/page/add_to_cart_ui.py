from playwright.sync_api import Page


class AddToCartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.add_to_cart_btn = "button:has-text('В корзину')"

    def search_and_add_to_cart(self, book_name: str) -> None:
        """Ищет книгу и добавляет ее в корзину."""
        self.page.goto("https://www.chitai-gorod.ru")
        self.page.fill("input[placeholder*='оиск']", book_name)
        self.page.press("input[placeholder*='оиск']", "Enter")

        # Ждем появления кнопки и кликаем
        self.page.wait_for_selector(self.add_to_cart_btn, timeout=10000)
        self.page.locator(self.add_to_cart_btn).first.click()