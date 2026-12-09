import pytest
import allure
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from conf import UI_url


@pytest.fixture
def driver(request) -> WebDriver:
    """
    Фикстура для запуска браузера, закрытия
    всплывающих окон и снятия скриншотов при падении.
    """
    _driver = webdriver.Chrome()
    _driver.maximize_window()
    _driver.get(UI_url)

    # Закрываем куки-баннер
    try:
        cookie_btn = WebDriverWait(_driver, 5).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, ".cookie-banner__button,"
                                 " [data-testid='cookie-accept']"))
        )
        cookie_btn.click()
    except Exception:
        pass

    # Закрываем соглашение (agreement-notice)
    try:
        agree_btn = WebDriverWait(_driver, 5).until(
            EC.element_to_be_clickable((
                By.CSS_SELECTOR, ".agreement-notice_button"))
        )
        agree_btn.click()
    except Exception:
        pass

    yield _driver

    # Снятие скриншота при падении теста
    if request.node.rep_call.failed:
        try:
            allure.attach(
                _driver.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            print(f"Не удалось сделать скриншот: {e}")

    _driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для определения статуса теста (упал/прошел)."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)