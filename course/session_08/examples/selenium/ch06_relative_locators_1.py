"""Session 8 – Selenium example from Chapter 6 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch06_relative_locators_1.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    # Setup: open the login page and wait for the form (details in Session 9)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    WebDriverWait(driver, 15).until(EC.visibility_of_element_located((By.NAME, "username")))

    # --- The example from the course ---
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.relative_locator import locate_with

    label = driver.find_element(By.XPATH, "//label[normalize-space()='Username']")
    field = driver.find_elements(locate_with(By.TAG_NAME, "input").below(label))[0]
finally:
    driver.quit()

