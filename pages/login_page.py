import time
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from INT2.basepage.basepage import BasePage


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    def username(self, user):
        usr = self.wait_until_element_is_clickable(By.XPATH, '//input[@id="user-name"]')
        usr.click()
        usr.send_keys(user)
        time.sleep(1)

    def password(self, pwd):
        passwo = self.wait_until_element_is_clickable(By.XPATH, '//input[@id="password"]')
        passwo.click()
        passwo.send_keys(pwd)
        time.sleep(1)

    def login(self):
        log_but = self.wait_until_element_is_clickable(By.XPATH, '//input[@id="login-button"]')
        log_but.click()

    def nextpage(self):
        time.sleep(2)
        inventory = self.driver.find_elements(By.XPATH, '//div[@data-test="inventory-container"]')
        error_msg = self.driver.find_elements(By.XPATH, '//h3[@data-test="error"]')

        if len(inventory) > 0 and inventory[0].is_displayed():
            print("login successful")
        elif len(error_msg) > 0 and error_msg[0].is_displayed():
            print("login failed")
