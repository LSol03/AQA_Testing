import pytest
from pages.main_page import MainPage
from pages.shop_page import ShopPage
from pages.smartphone_page import SmartPhonePage

class BaseTest:
    main_page: MainPage
    shop_page: ShopPage
    smartphone_page: SmartPhonePage

    @pytest.fixture(autouse=True)
    def setup(self, request, driver):
        request.cls.driver = driver
        request.cls.main_page = MainPage(driver)
        request.cls.shop_page = ShopPage(driver)
        request.cls.smartphone_page = SmartPhonePage(driver)