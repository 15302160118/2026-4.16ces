import pytest
import time
from selenium import webdriver

@pytest.fixture(scope="session")
def openwin():
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    driver = webdriver.Chrome(options=options)

    driver.get("https://www.baidu.com")
    driver.maximize_window()
    time.sleep(3)
    yield driver
    time.sleep(5)
    driver.quit()