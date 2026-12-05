"""Session 8 – Selenium example from Chapter 8 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch08_interactions_1.py"""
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
    from selenium.webdriver.common.keys import Keys

    username = driver.find_element(By.NAME, "username")
    username.click()                       # focus on the field (simulates a real click)
    username.send_keys("Admin")            # types character by character
    username.send_keys(Keys.TAB)           # special keys: TAB, ENTER, ESCAPE, arrows, etc.

    password = driver.find_element(By.NAME, "password")
    password.send_keys("admin123", Keys.ENTER)   # several arguments: text, then ENTER (submits the form)
finally:
    driver.quit()

