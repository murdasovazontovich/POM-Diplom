from selenium.webdriver.common.by import By


class FeedPageLocators:
    ORDER_NUMBER = (By.XPATH,"//p[contains(@class,'OrderFeed_number')]")
    TOTAL_DONE = (By.XPATH, "//p[contains(text(),'Выполнено за все время:')]/following-sibling::p")
    TODAY_DONE = (By.XPATH, "//p[contains(text(),'Выполнено за сегодня:')]/following-sibling::p")
    IN_PROGRESS_ORDERS = (By.XPATH, "//p[text()='В работе:']/following-sibling::ul[1]/li")