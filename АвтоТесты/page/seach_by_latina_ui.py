from playwright.sync_api import Page

class DeleteFromCartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        # Иконка корзины в шапке сайта
        self.cart_icon = "a[href*='/cart']"
        # Кнопка удаления товара (может потребоваться уточнение по DevTools)
        self.delete_btn = "button:has-text('Удалить')"

    def open_cart(self) -> None:
        """Переход в корзину."""
        self.page.goto("https://www.chitai-gorod.ru")
        self.page.locator(self.cart_icon).first.click()
        self.page.wait_for_load_state("networkidle")

    def delete_first_item(self) -> None:
        """Удаление первого товара из корзины."""
        if self.page.locator(self.delete_btn).count() > 0:
            self.page.locator(self.delete_btn).first.click()
