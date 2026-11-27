

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pytest
from INT2.pages.login_page import LoginPage


@pytest.mark.usefixtures("openbrowser")
class TestSauce:
    def test_login(self):
        lp = LoginPage(self.driver)
        lp.username("standard_user")
        lp.password("secret_sauce")
        lp.login()
        lp.nextpage()

