"""Page Object страницы медленного калькулятора."""
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    """Страница медленного калькулятора."""

    URL = ("https://bonigarcia.dev/selenium-webdriver-java/"
           "slow-calculator.html")

    DELAY_INPUT = (By.CSS_SELECTOR, "#delay")
    SCREEN = (By.CSS_SELECTOR, ".screen")

    def __init__(self, driver: WebDriver) -> None:
        """Создаёт страницу.

        :param driver: экземпляр веб-драйвера Selenium
        :return: None
        """
        self.driver = driver

    @allure.step("Открыть страницу калькулятора")
    def open(self) -> None:
        """Открывает страницу калькулятора в браузере.

        :return: None
        """
        self.driver.get(self.URL)

    @allure.step("Установить задержку {seconds} сек")
    def set_delay(self, seconds: int) -> None:
        """Задаёт задержку вычисления в поле delay.

        :param seconds: задержка в секундах
        :return: None
        """
        field = self.driver.find_element(*self.DELAY_INPUT)
        field.clear()
        field.send_keys(str(seconds))

    @allure.step("Нажать кнопку '{symbol}'")
    def click_button(self, symbol: str) -> None:
        """Нажимает одну кнопку калькулятора.

        :param symbol: символ на кнопке ("7", "+", "=" и т.д.)
        :return: None
        """
        locator = (By.XPATH, f"//span[text()='{symbol}']")
        self.driver.find_element(*locator).click()

    @allure.step("Ввести выражение на калькуляторе")
    def calculate(self, *symbols: str) -> None:
        """Последовательно нажимает кнопки калькулятора.

        :param symbols: символы кнопок в порядке нажатия
        :return: None
        """
        for symbol in symbols:
            self.click_button(symbol)

    @allure.step("Дождаться результата '{expected}' (до {timeout} сек)")
    def wait_for_result(self, expected: str, timeout: int) -> None:
        """Ждёт, пока на экране появится ожидаемый текст.

        :param expected: ожидаемый текст на экране
        :param timeout: максимальное время ожидания в секундах
        :return: None
        """
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(self.SCREEN, str(expected))
        )

    @allure.step("Получить результат с экрана")
    def get_result(self) -> str:
        """Возвращает текст с экрана калькулятора.

        :return: текст на экране
        """
        return self.driver.find_element(*self.SCREEN).text
