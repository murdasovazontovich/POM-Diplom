import allure
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators



class FeedPage(BasePage):
    @allure.step("Получить значение счётчика 'Выполнено за всё время'")
    def get_total_done(self):
        return int(self.wait_for_element(FeedPageLocators.TOTAL_DONE).text)

    @allure.step("Получить значение счётчика 'Выполнено за сегодня'")
    def get_today_done(self):
        return int(self.wait_for_element(FeedPageLocators.TODAY_DONE).text)

    @allure.step("Проверить, что номер заказа есть в блоке 'В работе'")
    def is_order_in_progress(self, order_number):
        return self.wait_text_in_elements(FeedPageLocators.IN_PROGRESS_ORDERS,order_number)

    