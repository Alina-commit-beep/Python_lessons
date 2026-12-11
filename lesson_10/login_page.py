"""Page Object страницы авторизации."""
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class LoginPage:
    """Страница авторизации интернет-магазина."""

    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT = (By.CSS_SELECTOR, "#user-name")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "#password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "#login-button")

    def __init__(self, driver: WebDriver) -> None:
        """Создаёт страницу.

        :param driver: экземпляр веб-драйвера Selenium
        :return: None
        """
        self.driver = driver

    @allure.step("Открыть страницу авторизации")
    def open(self) -> None:
        """Открывает страницу авторизации в браузере.

        :return: None
        """
        self.driver.get(self.URL)

    @allure.step("Авторизоваться под пользователем '{username}'")
    def login(self, username: str, password: str) -> None:
        """Вводит логин и пароль и нажимает Login.

        :param username: имя пользователя
        :param password: пароль
        :return: None
        """
        self.driver.find_element(*self.USERNAME_INPUT).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()
