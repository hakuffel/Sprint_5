from ..locators import DoskaPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker
from ..data import email, password

class TestRegistration:
    def test_successful_registration(self, driver):

        fake = Faker()

        wait = WebDriverWait(driver, 3)

        login_register_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_REGISTER_BUTTON))
        login_register_btn.click()

        no_acc_button = wait.until(EC.element_to_be_clickable(DoskaPageLocators.NO_ACCOUNT_BUTTON))
        no_acc_button.click()

        email_input = wait.until(EC.presence_of_element_located(DoskaPageLocators.EMAIL_INPUT))
        email_input.click()
        email_input.send_keys(fake.email())

        password_input = wait.until(EC.presence_of_element_located(DoskaPageLocators.PASSWORD_INPUT))
        password_input.click()
        password_input.send_keys(password)

        confirm_password = wait.until(EC.presence_of_element_located(DoskaPageLocators.CONFIRM_PASSWORD_INPUT))
        confirm_password.click()
        confirm_password.send_keys(password)

        create_acc = wait.until(EC.element_to_be_clickable(DoskaPageLocators.CREATE_ACCOUNT_BUTTON))
        create_acc.click()

        avatar = wait.until(EC.visibility_of_element_located(DoskaPageLocators.IMAGE_BUTTON))
        user_name = wait.until(EC.visibility_of_element_located(DoskaPageLocators.USER_NAME))

        assert avatar.is_displayed() and user_name.is_displayed() and user_name.text == "User."

    def test_register_with_incorrect_email(self, driver):

        email = 'test'

        wait = WebDriverWait(driver, 3)

        login_register_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_REGISTER_BUTTON))
        login_register_btn.click()

        no_acc_button = wait.until(EC.element_to_be_clickable(DoskaPageLocators.NO_ACCOUNT_BUTTON))
        no_acc_button.click()

        email_input = wait.until(EC.presence_of_element_located(DoskaPageLocators.EMAIL_INPUT))
        email_input.click()
        email_input.send_keys(email)

        create_acc = wait.until(EC.element_to_be_clickable(DoskaPageLocators.CREATE_ACCOUNT_BUTTON))
        create_acc.click()

        error_text = wait.until(EC.visibility_of_element_located(DoskaPageLocators.EMAIL_ERROR))
        email_container = driver.find_element(*DoskaPageLocators.EMAIL_CONTAINER)
        password_container = driver.find_element(*DoskaPageLocators.PASSWORD_CONTAINER)
        confirm_password_container = driver.find_element(*DoskaPageLocators.CONFIRM_PASSWORD_CONTAINER)

        assert error_text.is_displayed() and 'inputError' in email_container.get_attribute(
            'class') and "inputError" in password_container.get_attribute(
            'class') and "inputError" in confirm_password_container.get_attribute('class')

    def test_register_user_already_have_acc(self, driver):

        wait = WebDriverWait(driver, 3)

        login_register_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_REGISTER_BUTTON))
        login_register_btn.click()

        no_acc_button = wait.until(EC.element_to_be_clickable(DoskaPageLocators.NO_ACCOUNT_BUTTON))
        no_acc_button.click()

        email_input = wait.until(EC.presence_of_element_located(DoskaPageLocators.EMAIL_INPUT))
        email_input.click()
        email_input.send_keys(email)

        password_input = wait.until(EC.presence_of_element_located(DoskaPageLocators.PASSWORD_INPUT))
        password_input.click()
        password_input.send_keys(password)

        confirm_password = wait.until(EC.presence_of_element_located(DoskaPageLocators.CONFIRM_PASSWORD_INPUT))
        confirm_password.click()
        confirm_password.send_keys(password)

        create_acc = wait.until(EC.element_to_be_clickable(DoskaPageLocators.CREATE_ACCOUNT_BUTTON))
        create_acc.click()

        error_text = wait.until(EC.visibility_of_element_located(DoskaPageLocators.EMAIL_ERROR))
        email_container = driver.find_element(*DoskaPageLocators.EMAIL_CONTAINER)
        password_container = driver.find_element(*DoskaPageLocators.PASSWORD_CONTAINER)
        confirm_password_container = driver.find_element(*DoskaPageLocators.CONFIRM_PASSWORD_CONTAINER)

        assert error_text.is_displayed() and 'inputError' in email_container.get_attribute(
            'class') and "inputError" in password_container.get_attribute(
            'class') and "inputError" in confirm_password_container.get_attribute('class')
