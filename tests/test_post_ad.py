from ..locators import DoskaPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from ..data import email, password

class TestPostAd:
    def test_post_ad_by_not_auth_user(self, driver):
        wait = WebDriverWait(driver, 10)

        post_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.POST_AD_BUTTON))
        post_btn.click()

        auth_required = wait.until(EC.element_to_be_clickable(DoskaPageLocators.AUTH_REQUIRED_MESSAGE))
        text = auth_required.text

        assert text == 'Чтобы разместить объявление, авторизуйтесь'

    def test_successful_post_ad(self, driver):

        ad_title = 'Тестовое'

        wait = WebDriverWait(driver, 3)

        login_register_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_REGISTER_BUTTON))
        login_register_btn.click()

        email_field = wait.until(EC.presence_of_element_located(DoskaPageLocators.EMAIL_INPUT))
        email_field.send_keys(email)

        password_field = driver.find_element(*DoskaPageLocators.PASSWORD_INPUT)
        password_field.send_keys(password)

        login_btn = wait.until(EC.element_to_be_clickable(DoskaPageLocators.LOGIN_BUTTON))
        login_btn.click()

        wait.until(EC.visibility_of_element_located(DoskaPageLocators.IMAGE_BUTTON))
        wait.until(EC.visibility_of_element_located(DoskaPageLocators.USER_NAME))

        add_ad_button = wait.until(EC.element_to_be_clickable(DoskaPageLocators.POST_AD_BUTTON))
        add_ad_button.click()

        add_title = wait.until(EC.element_to_be_clickable(DoskaPageLocators.AD_TITLE_INPUT))
        add_title.click()
        add_title.send_keys(ad_title)

        category = wait.until(EC.element_to_be_clickable(DoskaPageLocators.CATEGORY_DROPDOWN_BUTTON))
        category.click()
        choose_category = wait.until(EC.element_to_be_clickable(DoskaPageLocators.HOBBY_CATEGORY))
        choose_category.click()

        condition_used = wait.until(EC.element_to_be_clickable(DoskaPageLocators.CONDITION_USED))
        condition_used.click()

        city_dropdown = wait.until(EC.element_to_be_clickable(DoskaPageLocators.CITY_DROPDOWN_BUTTON))
        city_dropdown.click()
        wait.until(EC.presence_of_element_located(DoskaPageLocators.CITY_LIST))
        choose_city = wait.until(EC.element_to_be_clickable(DoskaPageLocators.CITY_PETERSBURG))
        choose_city.click()

        description_field = wait.until(EC.element_to_be_clickable(DoskaPageLocators.DESCRIPTION_INPUT))
        description_field.click()
        description_field.send_keys("Описание")

        price_field = wait.until(EC.element_to_be_clickable(DoskaPageLocators.PRICE_INPUT))
        price_field.click()
        price_field.send_keys('4444')

        publish = driver.find_element(*DoskaPageLocators.PUBLISH_BUTTON)
        publish.click()
        wait.until(EC.staleness_of(publish))

        avatar = wait.until(EC.element_to_be_clickable(DoskaPageLocators.IMAGE_BUTTON))
        avatar.click()

        my_ads_title = wait.until(EC.visibility_of_element_located(DoskaPageLocators.MY_ADS))
        assert my_ads_title.is_displayed()

        created_ad_title = wait.until(EC.visibility_of_element_located(DoskaPageLocators.get_ad_title(ad_title)))
        assert created_ad_title.is_displayed()

