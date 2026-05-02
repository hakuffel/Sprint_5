from selenium.webdriver.common.by import By


class DoskaPageLocators:

    #Кнопки
    LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[text()='Вход и регистрация']")
    PUBLISH_BUTTON = (By.XPATH, "//button[text()='Опубликовать']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выйти']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Нет аккаунта']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Создать аккаунт']")
    ALREADY_HAVE_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Уже есть аккаунт']")
    POST_AD_BUTTON = (By.XPATH, "//button[text()='Разместить объявление']")

    HOBBY_CATEGORY = (By.XPATH, "//span[text()='Хобби']")
    CONDITION_NEW = (By.XPATH, "//label[text()='Новый']")
    CONDITION_USED = (By.XPATH, "//label[text()='Б/У']")
    CITY_LIST = (By.CSS_SELECTOR, "[class*='dropDownMenu_options']")
    CATEGORY_DROPDOWN_BUTTON = (By.XPATH, "//input[@name='category']/following-sibling::button")
    CITY_DROPDOWN_BUTTON = (By.XPATH, "//input[@name='city']/following-sibling::button")
    CITY_PETERSBURG = (By.XPATH, "//span[text()='Санкт-Петербург']")

    #Поля для ввода
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    CONFIRM_PASSWORD_INPUT = (By.NAME, "submitPassword")
    AD_TITLE_INPUT = (By.NAME, "name")
    DESCRIPTION_INPUT = (By.XPATH,
        "//textarea[contains(@placeholder,'Описание') or contains(@placeholder,'Описание товара') or @name='description']")
    PRICE_INPUT = (By.NAME, "price")

    #Для проверок
    USER_NAME = (By.CSS_SELECTOR, "h3.profileText.name")
    EMAIL_CONTAINER = (By.XPATH, "//input[@name='email']/parent::div")
    IMAGE_BUTTON = (By.CSS_SELECTOR, "button.circleSmall")
    PASSWORD_CONTAINER = (By.XPATH, "//input[@name='password']/parent::div")
    CONFIRM_PASSWORD_CONTAINER = (By.XPATH, "//input[@name='submitPassword']/parent::div")
    EMAIL_ERROR = (By.XPATH,
                   "//input[@name='email']/ancestor::div[contains(@class, 'popUp_inputColumn')]//span[text()='Ошибка']")
    AUTH_REQUIRED_MESSAGE = (By.XPATH, "//div[contains(@class, 'popUp_titleRow')]//h1")
    MY_ADS = (By.XPATH, "//*[contains(.,'Мои объявления')]")

    @staticmethod
    def get_ad_title(ad_title):
        return (By.XPATH, f"//h2[text()='{ad_title}']")

