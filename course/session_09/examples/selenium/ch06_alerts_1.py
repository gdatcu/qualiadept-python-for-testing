"""Session 9 – Selenium example from Chapter 6 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch06_alerts_1.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    wait = WebDriverWait(driver, 10)
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    result = (By.ID, "result")

    driver.find_element(By.XPATH, "//button[normalize-space()='Click for JS Confirm']").click()
    alert = wait.until(EC.alert_is_present())
    print(alert.text)                                      # → I am a JS Confirm
    alert.dismiss()                                        # Cancel
    print(driver.find_element(*result).text)               # → You clicked: Cancel

    driver.find_element(By.XPATH, "//button[normalize-space()='Click for JS Prompt']").click()
    alert = wait.until(EC.alert_is_present())
    alert.send_keys("QualiAdept")
    alert.accept()
    print(driver.find_element(*result).text)               # → You entered: QualiAdept
finally:
    driver.quit()
