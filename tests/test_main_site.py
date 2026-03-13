import allure
import pytest
from pages.main_page import MainPage
from curl import *


class TestMainPage:
    @allure.title("Переход в Конструктор")
    def test_constructor_transition(self, driver):
        main_page = MainPage(driver)
        main_page.click_on_constructor()

        assert main_page.find_assemble_burger()

    @allure.title("Переход в Ленту Заказов")
    def test_feed_order_transition(self, driver):
        main_page = MainPage(driver)
        main_page.click_on_feed_order()

        assert main_page.url == feed_url

    @allure.title("Клик по ингридиенту - появляется попап ")
    def test_ingredient_popup(self, driver):
        main_page = MainPage(driver)
        main_page.click_on_ingredient()

        assert main_page.wait_for_ingredient_popup().is_displayed()

    
    @allure.title("Закрытие попапа")
    def test_close_popup(self, driver):
        main_page = MainPage(driver)
        main_page.click_on_ingredient()
        main_page.click_on_cross()
        
        assert main_page.wait_popup_close()

    @allure.title("Увеличение счетчика при добавление булки")
    def test_counter_increases_after_adding_bun(self,driver):
        main_page = MainPage(driver)
        main_page.drag_bun_to_constructor()

        assert main_page.get_counter_text() == "2"