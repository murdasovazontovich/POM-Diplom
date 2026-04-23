import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

TIMEOUT = 10

class BasePage:
    def __init__(self, driver):
        self.driver = driver


    @property
    def url(self):
        return self.driver.current_url

    @allure.step("Подождать видимости элемента")
    def wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step("Скролл до элемента")
    def scroll_to_element(self, locator, timeout=TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Кликнуть на элемент")
    def click_on_element(self, locator, timeout=TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        element.click()

    @allure.step("Ввести текст в поле ввода")
    def send_keys_to_input(self, locator, keys, timeout=TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(keys)

    @allure.step("Получить текст элемента")
    def get_text_on_element(self, locator, timeout=TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        return element.text

    @allure.step("Подождать и проверить, что атрибут элемента содержит текст")
    def wait_for_attribute(self, locator, attribute, value, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.text_to_be_present_in_element_attribute(locator, attribute, value))
    
    @allure.step("Элемент отсутствует на странице")
    def is_element_not_present(self, locator, timeout=TIMEOUT):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return False
        except:
            return True
        
    @allure.step("Найти элемент")    
    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))

    @allure.step("Подождать пока элемент скроется")
    def wait_for_element_invisible(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))
    
    @allure.step("Попытаться скрыть модальное окно")
    def try_close_modal(self, close_locator, overlay_locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(overlay_locator))
            self.click_on_element(close_locator)
            WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(overlay_locator))
        except TimeoutException:
            pass
    
    @allure.step("Клик js")
    def click_with_js(self, locator, timeout=10):
        element = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Клик элемента js")
    def click_visible_element_with_js(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(lambda d: any(element.is_displayed() for element in d.find_elements(*locator)))
        visible_element = next(element for element in self.driver.find_elements(*locator) if element.is_displayed())
        self.driver.execute_script("arguments[0].click();", visible_element)

    @allure.step("Дождаться невидимого элемента")
    def wait_until_no_visible_elements(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(lambda d: all(not element.is_displayed() for element in d.find_elements(*locator)))
    
    @allure.step("Подождать пока текст элемента изменится")
    def wait_text_not_equal(self, locator, text, timeout=TIMEOUT):
        WebDriverWait(self.driver, timeout).until(lambda d: d.find_element(*locator).text.strip() != text)

    @allure.step("Подождать, пока текст появится в одном из элементов")
    def wait_text_in_elements(self, locator, text, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(lambda d: any(text in element.text for element in d.find_elements(*locator)))
    
    @allure.step("Драг энд Дроп")
    def drag_and_drop_element(self, source, target):
        ActionChains(self.driver).drag_and_drop(source, target).perform()