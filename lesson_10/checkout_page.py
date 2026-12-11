"""Page Object страницы оформления заказа."""
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CheckoutPage:
    """Страница оформления заказа интернет-магазина."""

    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "#first-name")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "#last-name")
    POSTAL_CODE_INPUT = (By.CSS_SELECTOR, "#postal-code")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "#continue")
    TOTAL_LABEL = (By.CSS_SELECTOR, ".summary_total_label")

    def __init__(self, driver: WebDriver) -> None:
        """Создаёт страницу.

        :param driver: экземпляр веб-драйвера Selenium
        :return: None
        """
        self.driver = driver

    @allure.step("Заполнить форму: {first_name} {last_name}, {postal_code}")
    def fill_form(self, first_name: str, last_name: str,
                  postal_code: str) -> None:
        """Заполняет данные покупателя.

        :param first_name: имя
        :param last_name: фамилия
        :param postal_code: почтовый индекс
        :return: None
        """
        self.driver.find_element(*self.FIRST_NAME_INPUT).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(last_name)
        self.driver.find_element(*self.POSTAL_CODE_INPUT).send_keys(
            postal_code
        )

    @allure.step("Нажать Continue")
    def click_continue(self) -> None:
        """Нажимает кнопку Continue.

        :return: None
        """
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    @allure.step("Получить итоговую сумму заказа")
    def get_total(self) -> str:
        """Возвращает текст с итоговой суммой заказа.

        :return: текст вида "Total: $58.29"
        """
        return self.driver.find_element(*self.TOTAL_LABEL).text
