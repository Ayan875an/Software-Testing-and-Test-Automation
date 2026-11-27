import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
#from selenium.webdriver.support.ui import WebDriverWait

@pytest.fixture(scope="class")
def openbrowser(request):
    chrome_options = Options()
    chrome_options.add_experimental_option("detach", True)  # Keeps browser open after script ends

    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    #wait = WebDriverWait(driver, 30)

    driver.get("https://www.saucedemo.com")
    time.sleep(2)
    request.cls.driver = driver
    #request.cls.wait = wait
    yield
    #driver.quit()