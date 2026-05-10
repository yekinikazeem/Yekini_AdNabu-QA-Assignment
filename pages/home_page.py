import os
from urllib.parse import quote_plus
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Here is to set up default URLs and password to login to the store.
class HomePage:
    HomePage = os.getenv(
        "homepage_url", "https://adnabu-store-assignment1.myshopify.com/"
    )
    Store_Password = os.getenv("SHOPIFY_STORE_PASSWORD", "AdNabuQA")

# These are the list of locators for finding the elements we need to interact with on the page.
    Password_Input = (By.ID, "password")
    Password_Submit_Btn = (By.XPATH, "//button[@type='submit']")

    Search_Toggle_Icon = (By.XPATH, "//summary[contains(@class, 'header__icon') and contains(@class, 'search')]")
    Search_Input_Bar = (By.XPATH, "//input[@id='Search-In-Modal']")
    Search_Btn = (By.XPATH, "//button[contains(@class, 'search__button') and contains(@class, 'field__button')]")

    Product_Name = (By.XPATH, "//div[@id='product-grid']//a[starts-with(@id,'CardLink') and contains(@class,'full-unstyled-link')]")
    Add_to_Cart_Btn = (By.XPATH, "//*[@id='ProductSubmitButton-template--19850788667482__main']")
    Cart_Count = (By.XPATH, "//*[contains(@class, 'cart-count-bubble')]")

# This class is to define the methods to interact with the elements on the home page, such as opening the website.
    def __init__(self, driver, timeout: int = 20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

# Open the website
    def open_website(self) -> None:
        self.driver.get(self.HomePage)
        self._unlock_store_if_needed()

# Check for password box, input the password and click the submit button
    def _unlock_store_if_needed(self) -> None:
        try:
            password_field = self.wait.until(
                EC.visibility_of_element_located(self.Password_Input)
            )
        except TimeoutException:
            return

        if not self.Store_Password:
            raise RuntimeError(
                "This Shopify store is password protected. "
                "Set SHOPIFY_STORE_PASSWORD in the environment to continue."
            )

        password_field.clear()
        password_field.send_keys(self.Store_Password)
        self._click(self.Password_Submit_Btn)
        self.wait.until(EC.staleness_of(password_field))

# Search for a product by toggling the search icon, enter product name in the search input bar and click the search button.
    def search_product(self, product_name: str) -> None:
        # Search for a product by name on the website
        self._click(self.Search_Toggle_Icon)
        search_input = self._wait_for_visible(self.Search_Input_Bar)
        search_input.clear()
        search_input.send_keys(product_name)
        self._click(self.Search_Btn)
        self._wait_for_clickable(self.Product_Name)

# Click on the first product in the search results to open its details page
    def open_first_product(self) -> None:
        self._click(self.Product_Name)

# Click the "Add to Cart" button on the product details page and wait for the cart count to update
    def add_product_to_cart(self) -> None:
        self._click(self.Add_to_Cart_Btn)
        self._wait_for_visible(self.Cart_Count)

# Check if the cart count is visible, indicating an item was added
    def verify_cart_updated(self) -> bool:
        cart_count = self._wait_for_visible(self.Cart_Count)
        return cart_count.is_displayed()

# Helper methods to interact with elements, such as clicking and waiting for elements to be clickable or visible.
    def _click(self, locator):
        element = self._wait_for_clickable(locator)
        element.click()
        return element

    def _wait_for_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))
    
    def _wait_for_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))