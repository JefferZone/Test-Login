import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.get("https://jqueryui.com/droppable/")
driver.maximize_window()
time.sleep(2)

driver.switch_to.frame(0)

source = driver.find_element(By.XPATH, '//*[@id="draggable"]')
target = driver.find_element(By.XPATH, '//*[@id="droppable"]')

action = ActionChains(driver)
action.drag_and_drop(source, target).perform()
time.sleep(2)

print(target.text)

driver.quit()


