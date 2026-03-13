import allure
from pages.feed_page import FeedPage
from pages.main_page import MainPage


class TestFeedOrder:

    @allure.title("При создании заказа увеличивается счётчик 'Выполнено за всё время'")
    def test_total_done_counter_increases(self, login):
        main_page = MainPage(login)
        feed_page = FeedPage(login)
        main_page.close_modal_if_present()
        main_page.click_on_feed_order()
        total_before = feed_page.get_total_done()

        main_page.click_on_constructor()
        main_page.create_order_and_get_number()
        main_page.close_modal_and_wait()
        main_page.click_on_feed_order()
        total_after = feed_page.get_total_done()

        assert total_after > total_before

    @allure.title("При создании заказа увеличивается счётчик 'Выполнено за сегодня'")
    def test_today_done_counter_increases(self, login):
        main_page = MainPage(login)
        feed_page = FeedPage(login)
        main_page.close_modal_if_present()
        main_page.click_on_feed_order()
        today_before = feed_page.get_today_done()

        main_page.click_on_constructor()
        main_page.create_order_and_get_number()
        main_page.close_modal_and_wait()
        main_page.click_on_feed_order()
        today_after = feed_page.get_today_done()

        assert today_after > today_before


    @allure.title("После оформления заказа его номер появляется в разделе 'В работе'")
    def test_order_number_appears_in_progress(self, login):
        main_page = MainPage(login)
        feed_page = FeedPage(login)
        main_page.close_modal_if_present()
        main_page.click_on_constructor()
        order_number = main_page.create_order_and_get_number()
        main_page.close_modal_and_wait()
        main_page.click_on_feed_order()

        assert feed_page.is_order_in_progress(order_number)