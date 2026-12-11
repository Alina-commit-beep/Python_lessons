"""Тесты медленного калькулятора."""
import allure
from selenium import webdriver

from calculator_page import CalculatorPage


@allure.feature("Калькулятор")
@allure.title("Медленный калькулятор: 7 + 8 = 15")
@allure.description(
    "Устанавливаем задержку 45 секунд, вычисляем 7 + 8 и проверяем, "
    "что после ожидания на экране отображается 15."
)
@allure.severity(allure.severity_level.NORMAL)
def test_slow_calculator() -> None:
    """Проверяет сложение на калькуляторе с задержкой."""
    driver = webdriver.Chrome()
    try:
        with allure.step("Открыть страницу и задать задержку 45 сек"):
            page = CalculatorPage(driver)
            page.open()
            page.set_delay(45)

        with allure.step("Вычислить 7 + 8"):
            page.calculate("7", "+", "8", "=")
            page.wait_for_result("15", timeout=50)

        with allure.step("Проверить, что результат равен 15"):
            assert page.get_result() == "15"
    finally:
        driver.quit()
