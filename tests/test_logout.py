from ..locators import DoskaPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..data import email, password

class TestLogout:
    def test_successful_logout(self, driver):

        wait = WebDriverWait(driver, 3)
        login_register_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_REGISTER_BUTTON))
        login_register_btn.click()

        email_field = wait.until(EC.presence_of_element_located(DoskaPageLocators.EMAIL_INPUT))
        email_field.send_keys(email)

        password_field = driver.find_element(*DoskaPageLocators.PASSWORD_INPUT)
        password_field.send_keys(password)

        login_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_BUTTON))
        login_btn.click()

        logout_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGOUT_BUTTON))
        logout_btn.click()

        wait.until(EC.invisibility_of_element_located(DoskaPageLocators.IMAGE_BUTTON))
        wait.until(EC.invisibility_of_element_located(DoskaPageLocators.USER_NAME))
        login_btn_after = wait.until(EC.visibility_of_element_located(DoskaPageLocators.LOGIN_REGISTER_BUTTON))
        assert login_btn_after.is_displayed()
