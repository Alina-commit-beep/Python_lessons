"""Page Object страницы корзины."""
from typing import List

import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class CartPage:
    """Страница корзины интернет-магазина."""

    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "#checkout")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")

    def __init__(self, driver: WebDriver) -> None:
        """Создаёт страницу.

        :param driver: экземпляр веб-драйвера Selenium
        :return: None
        """
        self.driver = driver

    @allure.step("Получить названия товаров в корзине")
    def get_item_names(self) -> List[str]:
        """Возвращает названия товаров, лежащих в корзине.

        :return: список названий товаров
        """
        items = self.driver.find_elements(*self.ITEM_NAMES)
        return [item.text for item in items]

    @allure.step("Нажать Checkout")
    def click_checkout(self) -> None:
        """Нажимает кнопку Checkout.

        :return: None
        """
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()
