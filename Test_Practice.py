import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

BASE_URL = "https://practicetestautomation.com"

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


def test_positive_login(driver):
    driver.get(BASE_URL + "/")
    time.sleep(0.5)
    assert driver.find_element(By.TAG_NAME, "h1").text == "Hello"

    driver.find_element(By.LINK_TEXT, "PRACTICE").click()
    time.sleep(0.5)
    assert "/practice/" in driver.current_url
    assert driver.find_element(By.TAG_NAME, "h1").text == "Practice"

    driver.find_element(By.LINK_TEXT, "Test Login Page").click()
    time.sleep(0.5)
    assert "/practice-test-login/" in driver.current_url

    driver.find_element(By.ID, "username").send_keys("student")
    time.sleep(0.5)
    driver.find_element(By.ID, "password").send_keys("Password123")
    time.sleep(0.5)
    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    assert "practicetestautomation.com/logged-in-successfully" in driver.current_url
    page_text = driver.find_element(By.TAG_NAME, "body").text
    assert "Congratulations" in page_text
    assert "successfully logged in" in page_text
    assert driver.find_element(By.LINK_TEXT, "Log out").is_displayed()


def test_negative_username(driver):
    driver.get(BASE_URL + "/practice-test-login/")
    time.sleep(0.5)

    driver.find_element(By.ID, "username").send_keys("incorrectUser")
    time.sleep(0.5)
    driver.find_element(By.ID, "password").send_keys("Password123")
    time.sleep(0.5)
    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    error_box = driver.find_element(By.ID, "error")
    assert error_box.is_displayed()
    assert error_box.text == "Your username is invalid!"


def test_negative_password(driver):
    driver.get(BASE_URL + "/practice-test-login/")
    time.sleep(0.5)

    driver.find_element(By.ID, "username").send_keys("student")
    time.sleep(0.5)
    driver.find_element(By.ID, "password").send_keys("incorrectPassword")
    time.sleep(0.5)
    driver.find_element(By.ID, "submit").click()
    time.sleep(0.5)

    error_box = driver.find_element(By.ID, "error")
    assert error_box.is_displayed()
    assert error_box.text == "Your password is invalid!"