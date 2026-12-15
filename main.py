import pytest
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait

from pages.home_page import HomePage
from pages.customer_page import FirstOrderPage
from pages.rental_page import SecondOrderPage
import data


class TestUrbanScooter:

    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.implicitly_wait(10)
        cls.wait = WebDriverWait(cls.driver, 10)
        cls.driver.maximize_window()

        cls.driver.get(data.URBAN_SCOOTER_URL)
        
    #######    
    # Crea los tests necesarios aquí
    #######

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()


if __name__ == "__main__":
    pytest.main([__file__])
