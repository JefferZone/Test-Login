import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote import switch_to
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()

driver.find_element(By.XPATH, '//*[@id="name"]').send_keys("Jefferson")
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="email"]').send_keys("cuyosjefferson@gmail.com")
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="phone"]').send_keys("09938965395")
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="textarea"]').send_keys("10F Bulacao")
time.sleep(1)

driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[3]/div[1]/label').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[3]/div[2]/label').click()
time.sleep(1)

driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[4]/div[1]/label').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[4]/div[2]/label').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[4]/div[3]/label').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[4]/div[4]/label').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[4]/div[5]/label').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[4]/div[6]/label').click()
time.sleep(1)
driver.find_element(By.XPATH, '//*[@id="post-body-1307673142697428135"]/div[4]/div[7]/label').click()
time.sleep(1)



