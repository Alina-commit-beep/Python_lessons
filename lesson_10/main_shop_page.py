"""Page Object главной страницы магазина."""
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class MainShopPage:
    """Главная страница интернет-магазина со списком товаров."""

    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")

    def __init__(self, driver: WebDriver) -> None:
        """Создаёт страницу.

        :param driver: экземпляр веб-драйвера Selenium
        :return: None
        """
        self.driver = driver

    @allure.step("Добавить в корзину товар '{product_id}'")
    def add_to_cart(self, product_id: str) -> None:
        """Добавляет один товар в корзину.

        :param product_id: идентификатор товара из id кнопки
            (например, "sauce-labs-backpack")
        :return: None
        """
        locator = (By.CSS_SELECTOR, f"#add-to-cart-{product_id}")
        self.driver.find_element(*locator).click()

    @allure.step("Добавить несколько товаров в корзину")
    def add_products(self, *product_ids: str) -> None:
        """Добавляет в корзину несколько товаров.

        :param product_ids: идентификаторы товаров
        :return: None
        """
        for product_id in product_ids:
            self.add_to_cart(product_id)

    @allure.step("Перейти в корзину")
    def go_to_cart(self) -> None:
        """Переходит в корзину по ссылке в шапке.

        :return: None
        """
        self.driver.find_element(*self.CART_LINK).click()
