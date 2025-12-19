from base.base_test import BaseTest
import allure
import pytest

@allure.feature("Buy smartphone")
class TestBuySmartphone(BaseTest):

    @allure.title("Buy smartphone")
    @allure.severity("Critical")
    #@pytest.mark.smoke
    def test_buy_smartphone(self):
        self.main_page.open()
        self.main_page.click_onlineShop_button()
        self.smartphone_page.is_opened()
        self.smartphone_page.click_smartPhone_button()
        #self.shop_page.is_opened()
        #self.shop_page.click_apple_button()
        #self.shop_page.click_setFilter_button()