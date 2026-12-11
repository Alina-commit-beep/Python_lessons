"""Тесты интернет-магазина."""
import allure
from selenium import webdriver

from cart_page import CartPage
from checkout_page import CheckoutPage
from login_page import LoginPage
from main_shop_page import MainShopPage


@allure.feature("Интернет-магазин")
@allure.title("Итоговая сумма заказа из трёх товаров")
@allure.description(
    "Авторизуемся, добавляем в корзину три товара, оформляем заказ "
    "и проверяем итоговую сумму на последнем шаге."
)
@allure.severity(allure.severity_level.CRITICAL)
def test_shop_total() -> None:
    """Проверяет итоговую сумму заказа при покупке трёх товаров."""
    driver = webdriver.Firefox()
    try:
        with allure.step("Авторизоваться в магазине"):
            login_page = LoginPage(driver)
            login_page.open()
            login_page.login("standard_user", "secret_sauce")

        with allure.step("Добавить товары в корзину и перейти в неё"):
            main_page = MainShopPage(driver)
            main_page.add_products(
                "sauce-labs-backpack",
                "sauce-labs-bolt-t-shirt",
                "sauce-labs-onesie",
            )
            main_page.go_to_cart()

        with allure.step("Перейти к оформлению заказа"):
            cart_page = CartPage(driver)
            cart_page.click_checkout()

        with allure.step("Заполнить данные покупателя"):
            checkout_page = CheckoutPage(driver)
            checkout_page.fill_form("Алина", "Челик", "123456")
            checkout_page.click_continue()
            total = checkout_page.get_total()
    finally:
        driver.quit()

    with allure.step("Проверить итоговую сумму: Total: $58.29"):
        assert total == "Total: $58.29"
