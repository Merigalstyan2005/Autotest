import pytest
from utils.driver import get_driver
from utils.allure_screenshot import attach_screenshot

# -------------------------------
# Фикстуры и хуки Pytest
# -------------------------------


@pytest.fixture(scope="function")
def driver():
    """
    Фикстура для инициализации и завершения работы WebDriver.

    Scope: function — создается новый драйвер для каждого теста.

    Usage:
        def test_example(driver):
            driver.get("https://example.com")
    """
    driver = get_driver()  # Получаем экземпляр WebDriver
    yield driver  # Передаем драйвер тесту
    driver.quit()  # Закрываем браузер после завершения теста


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Хук Pytest для прикрепления скриншота к Allure отчету в случае падения теста.

    Args:
        item: объект теста
        call: информация о выполнении теста

    Logic:
        1. Получаем результат теста через yield
        2. Если тест упал на этапе call:
            - получаем драйвер из аргументов теста
            - делаем скриншот и прикрепляем к Allure
    """
    outcome = yield
    rep = outcome.get_result()  # Получаем результат теста
    if rep.when == "call" and rep.failed:  # Проверяем, что тест упал именно при выполнении
        driver = item.funcargs.get("driver")  # Получаем драйвер из фикстуры
        if driver:
            # Делаем скриншот и прикрепляем к Allure
            attach_screenshot(driver, "failure_screenshot")