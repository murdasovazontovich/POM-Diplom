import allure
from pages.base_page import BasePage
from locators.login_locators import LoginLocators



class LoginUser(BasePage):
    @allure.step("Нажать на кнопку Личный Кабинет")
    def click_PA_button(self):
        self.click_on_element(LoginLocators.LOGIN_PERSONAL_ACC)

    @allure.step("Заполнить логин и пароль")
    def fill_login_form(self, email, password):
        self.send_keys_to_input(LoginLocators.LOGIN_EMAIL, email)
        self.send_keys_to_input(LoginLocators.LOGIN_PASSWORD, password)

    @allure.step("Подтвердить войти")
    def click_submit_login(self):
        self.click_on_element(LoginLocators.LOGIN_BUTTON)