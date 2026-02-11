from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_complete_order(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    inventory = InventoryPage(driver)
    cart = CartPage(driver)
    checkout = CheckoutPage(driver)

    # Login
    login.login("standard_user", "secret_sauce")

    # Add product
    inventory.add_backpack_to_cart()

    # Go to cart
    inventory.go_to_cart()

    # Checkout
    cart.click_checkout()

    # Enter details
    checkout.enter_user_details("Aman", "Test", "12345")

    # Finish order
    checkout.finish_order()

