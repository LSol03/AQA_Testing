from base.base_page import BasePage
from config.links import Links
from selenium.webdriver.support import expected_conditions as EC
import allure

class ShopPage(BasePage):
    PAGE_URL = Links.SHOP_PAGE
    APPLE_BUTTON =("xpath", '//span[text()="Apple"]')
    SET_FILTER_BUTTON = ("xpath", '//input[@id="set_filter"]')

    @allure.step("Click on 'APPLE' button")
    def click_apple_button(self):
        self.wait.until(EC.visibility_of_element_located(self.APPLE_BUTTON)).click()

    @allure.step("Click on 'Կիրառել' button")
    def click_setFilter_button(self):
        self.driver.execute_script("arguments[0].scrollIntoView();", self.SET_FILTER_BUTTON)
        self.wait.until(EC.visibility_of_element_located(self.SET_FILTER_BUTTON)).click()