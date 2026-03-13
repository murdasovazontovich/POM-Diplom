import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.common.action_chains import ActionChains


class MainPage(BasePage):
    @allure.step("Кликнуть на Конструктор")
    def click_on_constructor(self):
        self.click_on_element(MainPageLocators.CONSTRUCTOR)

    @allure.step("Дождаться видимости Соберите Бургер")
    def find_assemble_burger(self):
        return self.wait_for_element(MainPageLocators.ASSEMBLE_BURGER)
    
    @allure.step("Кликнуть на Ленту Заказов")
    def click_on_feed_order(self):
        self.click_on_element(MainPageLocators.FEED_ORDER)

    @allure.step("Кликнуть на ингредиент Флюоресцентная булка R2-D3")
    def click_on_ingredient(self):
        self.click_on_element(MainPageLocators.INGREDIENT_R2_D3)

    @allure.step("Дождаться видимости попапа про ингредиент")
    def wait_for_ingredient_popup(self):
        return self.wait_for_element(MainPageLocators.POPUP_R2_D3)
    
    @allure.step("Кликнуть на крестик попапа")
    def click_on_cross(self):
        self.click_on_element(MainPageLocators.CLOSE_POPUP)

    @allure.step("Дождаться пока попап скроется")
    def wait_popup_close(self):
        return self.wait_for_element_invisible(MainPageLocators.POPUP_TITLE)
    
    @allure.step("Перетащить булку в конструктор")
    def drag_bun_to_constructor(self):
        ingredient = self.wait_for_element(MainPageLocators.INGREDIENT_R2_D3)
        drop_zone = self.wait_for_element(MainPageLocators.BUN_DROP_ZONE)
        ActionChains(self.driver)\
            .drag_and_drop(ingredient, drop_zone)\
            .perform()
        
    @allure.step("Получить значение счётчика ингредиента")
    def get_counter_text(self):
        return self.find_element(MainPageLocators.COUNTER_R2_D3).text
    

    @allure.step("Нажать на кнопку оформить заказ")
    def click_on_make_order(self):
        self.click_on_element(MainPageLocators.ORDER_BUTTON)

    @allure.step("Получить номер заказа")
    def get_order_number(self):
        number = self.get_text_on_element(MainPageLocators.ORDER_NUMBER)
        if number == "9999":
            self.wait_text_not_equal(MainPageLocators.ORDER_NUMBER, "9999")
            number = self.get_text_on_element(MainPageLocators.ORDER_NUMBER)
        return number

    @allure.step("Создать заказ и получить его номер")
    def create_order_and_get_number(self):
        self.drag_bun_to_constructor()
        self.click_on_make_order()
        return self.get_order_number()
    
    @allure.step("Закрыть модальное окно и дождаться его исчезновения")
    def close_modal_and_wait(self):
        self.click_visible_element_with_js(MainPageLocators.CLOSE_POPUP)
        self.wait_until_no_visible_elements(MainPageLocators.MODAL_OVERLAY, timeout=10)
        self.wait_until_no_visible_elements(MainPageLocators.CLOSE_POPUP, timeout=10)
    
    @allure.step("Закрыть модальное окно, если оно открыто")
    def close_modal_if_present(self):
        self.try_close_modal(MainPageLocators.CLOSE_POPUP, MainPageLocators.MODAL_OVERLAY)