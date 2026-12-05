"""Session 8 – Selenium example from Chapter 8 (requires Chrome and: pip install -r requirements.txt).
Run from the project root: python examples/selenium/ch08_interactions_3.py"""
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
    from selenium.webdriver.common.keys import Keys

    field = driver.find_element(By.NAME, "username")
    field.send_keys(Keys.CONTROL, "a")     # on macOS: Keys.COMMAND
    field.send_keys(Keys.BACKSPACE)
    field.send_keys("Admin")
finally:
    driver.quit()

