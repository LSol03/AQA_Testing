from base.base_page import BasePage
from config.links import Links
from selenium.webdriver.support import expected_conditions as EC
import allure

class SmartPhonePage(BasePage):
    PAGE_URL = Links.SMARTPHONE_PAGE
    SMARTPHONE_BUTTON = ("xpath", '(//li[@id="Սմարթֆոններ"])[1]')

    @allure.step("Click on 'Սմարթֆոններ' button")
    def click_smartPhone_button(self):
        self.wait.until(EC.visibility_of_element_located(self.SMARTPHONE_BUTTON)).click()