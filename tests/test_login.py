from ..locators import DoskaPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..data import email, password

class TestLogin:
    def test_successful_login(self, driver):

        wait = WebDriverWait(driver, 3)
        login_register_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_REGISTER_BUTTON))
        login_register_btn.click()


        email_field = wait.until(EC.presence_of_element_located(DoskaPageLocators.EMAIL_INPUT))
        email_field.send_keys(email)

        password_field = driver.find_element(*DoskaPageLocators.PASSWORD_INPUT)
        password_field.send_keys(password)

        login_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_BUTTON))
        login_btn.click()

        avatar = wait.until(EC.visibility_of_element_located(DoskaPageLocators.IMAGE_BUTTON))
        user_name = wait.until(EC.visibility_of_element_located(DoskaPageLocators.USER_NAME))

        assert avatar.is_displayed() and user_name.is_displayed() and user_name.text == "User."
