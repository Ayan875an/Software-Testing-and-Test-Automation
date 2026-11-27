import time
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
import pytest

class BasePage:
    def __init__(self, driver):
        self.driver = driver



    def wait_until_element_is_clickable(self,locatortype,locatorpath):
        wait = WebDriverWait(self.driver, 30)
        path = wait.until(EC.element_to_be_clickable((locatortype,locatorpath)))
        return path

