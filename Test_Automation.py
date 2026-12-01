import time
import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By

@pytest.fixture()
def test_setup():
    global driver
    driver = webdriver.Chrome()
    driver.get("https://testautomationpractice.blogspot.com/")
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield
    print("\nTest Completed")


def test_title(test_setup):
    title = driver.title
    assert title == "Automation Testing Practice"


def test_fillup(test_setup):
    driver.find_element(By.ID, 'name').send_keys("Software Testing")
    time.sleep(1)