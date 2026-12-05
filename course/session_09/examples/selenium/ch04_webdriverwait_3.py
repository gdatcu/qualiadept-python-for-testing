"""Session 9 – Selenium example from Chapter 4 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch04_webdriverwait_3.py"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Chrome()
try:
    # Setup: log in as Admin, then open PIM > Employee List
    wait = WebDriverWait(driver, 15)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
    wait.until(EC.url_contains("/dashboard"))
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/pim/viewEmployeeList")
    wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".oxd-table-card")))

    # --- The example from the course ---
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.wait import WebDriverWait

    wait = WebDriverWait(driver, 10)
    # The “(N) Records Found” text above the PIM table, checked live: “(2) Records Found”
    records = wait.until(lambda d: d.find_element(
        By.CSS_SELECTOR, ".orangehrm-horizontal-padding span.oxd-text").text)
    print(records)
finally:
    driver.quit()

