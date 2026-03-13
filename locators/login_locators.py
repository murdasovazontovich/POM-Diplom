from selenium.webdriver.common.by import By

class LoginLocators:
    LOGIN_PERSONAL_ACC= (By.XPATH, "//p[contains(., 'Личный Кабинет')]")
    LOGIN_EMAIL = (By.XPATH, "//input[@name='name']")
    LOGIN_PASSWORD = (By.XPATH, "//input[@name='Пароль']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(.,'Войти')]")