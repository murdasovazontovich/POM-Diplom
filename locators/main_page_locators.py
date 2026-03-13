from selenium.webdriver.common.by import By

class MainPageLocators:
    CONSTRUCTOR = (By.XPATH, "//a[.//p[contains(text(),'Конструктор')]]")
    ASSEMBLE_BURGER = (By.XPATH, "//h1[contains(text(),'Соберите бургер')]")
    FEED_ORDER = (By.XPATH, "//a[@href='/feed']")
    INGREDIENT_R2_D3 = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")
    POPUP_R2_D3 = (By.XPATH, "//img[@src='https://code.s3.yandex.net/react/code/bun-01.png']")
    CLOSE_POPUP = (By.XPATH, "//button[contains(@class,'Modal_modal__close')]")
    POPUP_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")
    BUN_DROP_ZONE = (By.XPATH, "//span[contains(text(),'Перетяните булочку сюда')]")
    COUNTER_R2_D3 = (By.XPATH, "//p[contains(@class,'counter_counter__num')]")
    ORDER_BUTTON = (By.XPATH, "//button[contains(.,'Оформить заказ')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class,'text_type_digits-large')]")
    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class,'Modal_modal_overlay')]")