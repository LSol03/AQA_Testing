from base.base_page import BasePage
from config.links import Links
from selenium.webdriver.support import expected_conditions as EC
import allure

class MainPage(BasePage):
    PAGE_URL = Links.HOST
    SHOP_BUTTON = ("xpath", "(//span[text()='Օնլայն խանութ'])[2]")

    @allure.step("Click on 'Օնլայն խանութ' button")
    def click_onlineShop_button(self):
        self.wait.until(EC.visibility_of_element_located(self.SHOP_BUTTON)).click()