from pages.home_page import HomePage
from utils.driver_setup import get_driver
import time


def test_search_and_add_to_cart():
    driver = get_driver()

    try:
        home = HomePage(driver)

        home.open_website()
        time.sleep(3)

        home.search_product("snowboard")
        time.sleep(3)

        home.open_first_product()
        time.sleep(3)

        home.add_product_to_cart()
        time.sleep(3)

        assert home.verify_cart_updated(), "Cart should show at least one item after adding a product"
    finally:
        driver.quit()