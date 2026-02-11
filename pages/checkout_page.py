from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")

    # This element only exists on Overview page
    FINISH_BTN = (By.ID, "finish")

    def enter_user_details(self, first, last, zip_code):
        # Fill first name
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
        ).send_keys(first)

        # Fill last name
        self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME)
        ).send_keys(last)

        # Fill postal code
        self.wait.until(
            EC.visibility_of_element_located(self.POSTAL_CODE)
        ).send_keys(zip_code)

        # Click continue
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BTN)
        ).click()

        # IMPORTANT: wait until Overview page loads
        self.wait.until(
            EC.visibility_of_element_located(self.FINISH_BTN)
        )

    def finish_order(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FINISH_BTN)
        ).click()
